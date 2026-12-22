# Precedence check (docs/stage4_plan.md section 6). Called from 08d.
# Usage: Rscript R/riclpm.R <input_wide.csv> <output_dir>
# Input: one row per country, columns a1..aK (access) and c1..cK (coverage), both in units of 10 points.
# Model 1: RI-CLPM (Hamaker et al., 2015). Model 2: CLPM without random intercepts (fallback).
# With about 33 countries, lagged paths and residual (co)variances are held equal over time; means are free.
suppressPackageStartupMessages(library(lavaan))
args <- commandArgs(trailingOnly = TRUE)
d <- read.csv(args[1]); out <- args[2]
K <- sum(grepl("^a[0-9]+$", names(d))); w <- 1:K
p <- function(...) paste0(...)

lags <- function(a, c) c(
  p(a, 2:K, " ~ aa*", a, 1:(K - 1), " + ac*", c, 1:(K - 1)),
  p(c, 2:K, " ~ ca*", a, 1:(K - 1), " + cc*", c, 1:(K - 1)),
  p(a, "1 ~~ ", a, "1"), p(c, "1 ~~ ", c, "1"), p(a, "1 ~~ ", c, "1"),
  p(a, 2:K, " ~~ va*", a, 2:K), p(c, 2:K, " ~~ vc*", c, 2:K), p(a, 2:K, " ~~ vac*", c, 2:K))
means <- p(c(p("a", w), p("c", w)), " ~ 1")

riclpm <- c(
  p("RIa =~ ", paste0("1*a", w, collapse = " + ")), p("RIc =~ ", paste0("1*c", w, collapse = " + ")),
  "RIa ~~ RIa", "RIc ~~ RIc", "RIa ~~ RIc",
  p("wa", w, " =~ 1*a", w), p("wc", w, " =~ 1*c", w),
  p("a", w, " ~~ 0*a", w), p("c", w, " ~~ 0*c", w), means, lags("wa", "wc"))
clpm <- c(means, lags("a", "c"))

est <- fits <- NULL
for (m in c("RI-CLPM", "CLPM")) {
  warn <- character()
  f <- withCallingHandlers(
    tryCatch(lavaan(paste(if (m == "CLPM") clpm else riclpm, collapse = "\n"), data = d, missing = "fiml",
                    meanstructure = TRUE, fixed.x = FALSE, h1 = FALSE, baseline = FALSE, test = "none",
                    control = list(iter.max = 20000)), error = function(e) {warn <<- c(warn, conditionMessage(e)); NULL}),
    warning = function(x) {warn <<- c(warn, conditionMessage(x)); invokeRestart("muffleWarning")})
  conv <- !is.null(f) && lavInspect(f, "converged")
  adm <- conv && suppressWarnings(lavInspect(f, "post.check"))
  if (conv) {
    e <- parameterEstimates(f, remove.nonfree = FALSE)
    lab <- c(aa = "access(t) -> access(t+1)", ac = "coverage(t) -> access(t+1)",
             ca = "access(t) -> coverage(t+1)", cc = "coverage(t) -> coverage(t+1)")
    q <- e[e$label %in% names(lab) & !duplicated(e$label), c("label", "est", "se", "z", "pvalue", "ci.lower", "ci.upper")]
    q$path <- lab[q$label]; q$model <- m
    v <- e[e$op == "~~" & e$lhs %in% c("RIa", "RIc") & e$lhs == e$rhs, ]
    if (nrow(v)) q <- rbind(q, data.frame(label = v$lhs, v[c("est", "se", "z", "pvalue", "ci.lower", "ci.upper")],
                                          path = paste("variance", v$lhs), model = m))
    est <- rbind(est, q)
  }
  fits <- rbind(fits, data.frame(model = m, converged = conv, admissible = adm, n_countries = nrow(d), waves = K,
    n_par = if (conv) attr(logLik(f), "df") else NA, loglik = if (conv) as.numeric(logLik(f)) else NA,
    AIC = if (conv) AIC(f) else NA, BIC = if (conv) BIC(f) else NA,
    messages = gsub("[\r\n ]+", " ", paste(unique(warn), collapse = " | "))))
}
write.csv(est, file.path(out, "precedence_paths.csv"), row.names = FALSE)
write.csv(fits, file.path(out, "precedence_fit.csv"), row.names = FALSE)
