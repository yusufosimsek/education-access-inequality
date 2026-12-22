"""Shared functions of the stage 4 notebooks (08a-08c). Rules: docs/stage4_plan.md section 2.

fit_lmm() estimates a linear mixed model by REML with the variance parameters
profiled out, from per-country cross-products. A country-cluster bootstrap
resample is then only a vector of country multiplicities, so 2,000 refits are
cheap. Point estimates and SEs are compared with statsmodels in the notebooks.
"""
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import optimize, stats
from statsmodels.stats.diagnostic import lilliefors
from statsmodels.stats.outliers_influence import variance_inflation_factor

SEED, B, ALPHA = 2026, 2000, 0.05


class LMM:
    """y = X b + Z u_g + e.  Z = [1] or [1, t]; u_g ~ N(0, s2 T T'), T lower triangular."""

    def __init__(self, y, X, groups, t=None):
        self.names = list(X.columns)
        self.y, self.X = np.asarray(y, float), X.to_numpy(float)
        self.codes, self.ids = pd.factorize(np.asarray(groups))
        n = len(self.y)
        self.Z = np.ones((n, 1)) if t is None else np.column_stack([np.ones(n), np.asarray(t, float)])
        G = len(self.ids)
        idx = [np.flatnonzero(self.codes == g) for g in range(G)]
        self.n = np.array([len(i) for i in idx])
        XX, Z, y_ = self.X, self.Z, self.y
        self.xx = np.stack([XX[i].T @ XX[i] for i in idx])
        self.xy = np.stack([XX[i].T @ y_[i] for i in idx])
        self.yy = np.array([y_[i] @ y_[i] for i in idx])
        self.zz = np.stack([Z[i].T @ Z[i] for i in idx])
        self.zx = np.stack([Z[i].T @ XX[i] for i in idx])
        self.zy = np.stack([Z[i].T @ y_[i] for i in idx])
        self.q = self.Z.shape[1]
        self.start = np.array([1.0]) if self.q == 1 else np.array([1.0, 0.0, 0.3])

    def _T(self, th):
        return np.array([[th[0]]]) if self.q == 1 else np.array([[th[0], 0.0], [th[1], th[2]]])

    def _solve(self, th, w):
        T = self._T(th)
        M = np.eye(self.q) + T.T @ self.zz @ T
        K = T @ np.linalg.solve(M, np.broadcast_to(T.T, M.shape))          # T M^-1 T'
        KZx = K @ self.zx
        A = np.tensordot(w, self.xx - np.swapaxes(self.zx, 1, 2) @ KZx, 1)
        b = w @ (self.xy - np.einsum("gji,gj->gi", KZx, self.zy))
        c = w @ (self.yy - np.einsum("gi,gij,gj->g", self.zy, K, self.zy))
        keep = np.diag(A) > 1e-10                                            # dummies absent from a resample
        A_, b_ = A[np.ix_(keep, keep)], b[keep]
        beta = np.linalg.solve(A_, b_)
        df = w @ self.n - keep.sum()
        s2 = (c - beta @ b_) / df
        dev = df * np.log(s2) + w @ np.linalg.slogdet(M)[1] + np.linalg.slogdet(A_)[1]
        return dev, beta, s2, A_, keep, K

    def fit(self, w=None, start=None, tol=1e-7):
        w = np.ones(len(self.ids)) if w is None else w
        f = lambda th: self._solve(th, w)[0]
        if self.q == 1:
            r = optimize.minimize_scalar(lambda x: f([np.exp(x)]), bounds=(-8, 6), method="bounded",
                                         options={"xatol": 1e-6})
            th, ok = np.array([np.exp(r.x)]), r.success
        else:
            r = optimize.minimize(f, self.start if start is None else start, method="Nelder-Mead",
                                  options={"xatol": tol ** 0.5, "fatol": tol, "maxiter": 4000, "maxfev": 4000})
            th, ok = r.x, r.success
        return th, ok

    def full(self):
        th, ok = self.fit()
        if self.q == 2:                                                      # restart: guard against a local stop
            th, ok = self.fit(start=th * 1.1 + 0.05, tol=1e-10)
        dev, beta, s2, A, keep, K = self._solve(th, np.ones(len(self.ids)))
        if not keep.all():
            raise ValueError("empty column in the design matrix")
        V = s2 * np.linalg.inv(A)
        r = self.y - self.X @ beta
        zr = np.stack([self.Z[self.codes == g].T @ r[self.codes == g] for g in range(len(self.ids))])
        u = np.einsum("gij,gj->gi", K, zr)
        T = self._T(th)
        self.theta = th
        return {"names": self.names, "beta": beta, "V": V, "s2": s2, "re_cov": s2 * T @ T.T, "converged": bool(ok),
                "resid": r - np.einsum("ij,ij->i", self.Z, u[self.codes]), "n_obs": len(self.y),
                "n_countries": len(self.ids)}

    def _boot_chunk(self, W):
        out = np.full((len(W), len(self.names)), np.nan)
        for k, w in enumerate(W):
            try:
                th, ok = self.fit(w, start=self.theta, tol=1e-6)
                if ok:
                    _, beta, _, _, keep, _ = self._solve(th, w)
                    out[k, keep] = beta
            except np.linalg.LinAlgError:
                continue
        return out

    def boot(self, b=B, seed=SEED, jobs=3):
        """b x p matrix of fixed effects; countries are resampled with replacement."""
        rng = np.random.default_rng(seed)
        G = len(self.ids)
        W = np.stack([np.bincount(rng.integers(0, G, G), minlength=G).astype(float) for _ in range(b)])
        # BLAS threads are limited to one per worker by joblib; draws do not depend on `jobs`
        return np.vstack(Parallel(n_jobs=jobs, max_nbytes=None)(delayed(self._boot_chunk)(c) for c in np.array_split(W, 4 * jobs)))


def normality(x):
    """Project rule: KS (Lilliefors) p >= .05 -> normal; else |skew|, |excess kurtosis| <= 3 -> accepted."""
    x = np.asarray(x, float)
    ks, p = lilliefors(x, dist="norm", pvalmethod="table" if len(x) < 30 else "approx")
    sk, ku = stats.skew(x, bias=False), stats.kurtosis(x, bias=False)
    verdict = "normal (KS)" if p >= ALPHA else ("normal kabul (±3)" if max(abs(sk), abs(ku)) <= 3 else "normal değil")
    return {"ks": ks, "ks_p": p, "skew": sk, "ex_kurt": ku, "normality": verdict, "normal": verdict != "normal değil"}


def contrast(fit, weights):
    c = np.zeros(len(fit["names"]))
    for k, v in weights.items():
        c[fit["names"].index(k)] = v
    return c


def infer(fit, boots, weights, scale=1.0):
    """Model-based and bootstrap inference for a linear combination of the fixed effects."""
    c = contrast(fit, weights) * scale
    est, se = c @ fit["beta"], np.sqrt(c @ fit["V"] @ c)
    out = {"estimate": est, "se": se, "p_model": 2 * stats.norm.sf(abs(est / se))}
    if boots is None:                                                        # bootstrap not needed (normality accepted)
        return out
    d = boots[:, c != 0] @ c[c != 0]
    d = d[~np.isnan(d)]
    return {**out, "draws": d,
            "p_boot": min(1.0, 2 * (min((d <= 0).sum(), (d >= 0).sum()) + 1) / (len(d) + 1)), "n_boot": len(d)}


def ci(r, kind, level=0.95):
    a = (1 - level) / 2
    if kind == "bootstrap":
        return tuple(np.quantile(r["draws"], [a, 1 - a]))
    z = stats.norm.ppf(1 - a) if r.get("df") is None else stats.t.ppf(1 - a, r["df"])
    return r["estimate"] - z * r["se"], r["estimate"] + z * r["se"]


def holm_table(rows):
    """rows: list of dicts with 'r' (infer output), 'kind' and labels. Adds CI, raw/Holm p and the Holm CI.

    Holm CI: step-down level 1 - alpha/(m - rank + 1), so it excludes 0 exactly when the Holm test rejects
    (after a non-rejection, later tests are not rejected either)."""
    p = np.array([x["r"]["p_boot"] if x["kind"] == "bootstrap" else x["r"]["p_model"] for x in rows])
    m, order = len(p), np.argsort(p)
    adj, running = np.empty(m), 0.0
    out = [None] * m
    for k, i in enumerate(order):
        running = max(running, min(1.0, (m - k) * p[i]))
        adj[i] = running
        r, kind = rows[i]["r"], rows[i]["kind"]
        lo, hi = ci(r, kind)
        hlo, hhi = ci(r, kind, 1 - ALPHA / (m - k))
        lab = {a: b for a, b in rows[i].items() if a not in ("r", "kind")}
        out[i] = {**lab, "estimate": r["estimate"], "ci_low": lo, "ci_high": hi, "p_raw": p[i], "p_holm": adj[i],
                  "holm_ci_low": hlo, "holm_ci_high": hhi,
                  "significant": bool(adj[i] < ALPHA and (hlo > 0 or hhi < 0)), "ci_type": kind,
                  "model_ci_low": ci(r, "model")[0], "model_ci_high": ci(r, "model")[1], "p_model": r["p_model"]}
        if "draws" in r:
            blo, bhi = ci(r, "bootstrap")
            out[i].update(boot_ci_low=blo, boot_ci_high=bhi, p_boot=r["p_boot"], n_boot=r["n_boot"])
    return pd.DataFrame(out)


def vif(X):
    """VIF of every regressor except the constant (D11)."""
    a = X.to_numpy(float)
    return {c: variance_inflation_factor(a, j) for j, c in enumerate(X.columns) if c != "const"}
