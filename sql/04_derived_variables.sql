/* =====================================================================
   04_derived_variables.sql
   Purpose : Derived variables used by the hypotheses.
             an.v_panel_derived    : row-level derived variables (gaps, flags, periods)
             an.country_var_stats  : per country x variable: coverage and trend slope
             an.oecd_members       : current OECD members (38), for benchmarks
             an.tur_position       : Türkiye vs all countries, OECD and upper-middle income
   Depends : 03
   Note    : income_group and OECD membership are CURRENT classifications applied
             to all years. Mention this in the limitations section of the report.
   ===================================================================== */
USE SDG4;
GO

/* ---------- 1. Row-level derived variables ---------- */
CREATE OR ALTER VIEW an.v_panel_derived AS
SELECT  p.*,
        -- H2: absolute wealth gap (percentage points), richest minus poorest quintile
        p.cr_1_q5 - p.cr_1_q1                              AS gap_abs_1,
        p.cr_2_q5 - p.cr_2_q1                              AS gap_abs_2,
        p.cr_3_q5 - p.cr_3_q1                              AS gap_abs_3,
        -- H2 (MMI): richest quintile has reached saturation at this level
        CASE WHEN p.cr_1_q5 >= 95 THEN 1 WHEN p.cr_1_q5 IS NOT NULL THEN 0 END AS q5_saturated_1,
        CASE WHEN p.cr_2_q5 >= 95 THEN 1 WHEN p.cr_2_q5 IS NOT NULL THEN 0 END AS q5_saturated_2,
        CASE WHEN p.cr_3_q5 >= 95 THEN 1 WHEN p.cr_3_q5 IS NOT NULL THEN 0 END AS q5_saturated_3,
        -- H2: inequality shift; positive = inequality is larger at upper secondary than at primary
        p.cr_1_wpia - p.cr_3_wpia                          AS ineq_shift,
        -- H1: learning-adjusted completion (share of the age group that completes AND is proficient)
        p.cr_2 * p.prof_read_lowsec / 100.0                AS learning_adj_cr_read,
        p.cr_2 * p.prof_math_lowsec / 100.0                AS learning_adj_cr_math,
        -- periods
        CASE WHEN p.[year] >= 2015 THEN 1 ELSE 0 END       AS post_sdg,
        CASE WHEN p.[year] IN (2020, 2021) THEN 1 ELSE 0 END AS covid,
        LOG(p.gdp_pc_ppp)                                  AS log_gdp_pc_ppp
FROM an.panel_wide AS p;
GO

/* ---------- 2. Coverage and trend per country x variable ---------- */
-- expansion_rate = OLS slope of value on year (points per year), observed values only.
-- Computed only where a country has at least 5 observed (non-estimate) values.
DROP TABLE IF EXISTS an.country_var_stats;
SELECT  s.country_id,
        s.var_name,
        COUNT(*)                                       AS n_obs_total,
        SUM(1 - s.is_estimate)                         AS n_obs_real,
        MIN(s.[year])                                  AS first_year,
        MAX(s.[year])                                  AS last_year,
        2025 - MAX(CASE WHEN s.is_estimate = 0 THEN s.[year] END) AS years_since_last_real,
        CASE WHEN SUM(1 - s.is_estimate) >= 5 THEN
            (  SUM(1 - s.is_estimate) * SUM(CASE WHEN s.is_estimate = 0 THEN 1.0 * s.[year] * s.[value] END)
             - SUM(CASE WHEN s.is_estimate = 0 THEN 1.0 * s.[year] END) * SUM(CASE WHEN s.is_estimate = 0 THEN s.[value] END) )
          / NULLIF(  SUM(1 - s.is_estimate) * SUM(CASE WHEN s.is_estimate = 0 THEN 1.0 * s.[year] * s.[year] END)
                   - SQUARE(SUM(CASE WHEN s.is_estimate = 0 THEN 1.0 * s.[year] END)), 0)
        END                                            AS expansion_rate
INTO    an.country_var_stats
FROM    an.sdg_long AS s
WHERE   s.[year] >= 2000
GROUP BY s.country_id, s.var_name;
GO

/* ---------- 3. OECD members (current, 38) ---------- */
DROP TABLE IF EXISTS an.oecd_members;
CREATE TABLE an.oecd_members (country_id VARCHAR(10) PRIMARY KEY);
INSERT INTO an.oecd_members VALUES
('AUS'),('AUT'),('BEL'),('CAN'),('CHL'),('COL'),('CRI'),('CZE'),('DNK'),('EST'),
('FIN'),('FRA'),('DEU'),('GRC'),('HUN'),('ISL'),('IRL'),('ISR'),('ITA'),('JPN'),
('KOR'),('LVA'),('LTU'),('LUX'),('MEX'),('NLD'),('NZL'),('NOR'),('POL'),('PRT'),
('SVK'),('SVN'),('ESP'),('SWE'),('CHE'),('TUR'),('GBR'),('USA');
GO

/* ---------- 4. Türkiye's position, per variable and year ---------- */
-- percentile_rank: share of countries Türkiye is ABOVE in raw value (0-1).
-- For 'low is better' variables (rofst_*), better_rank flips it so 1 = best.
-- Benchmark means are unweighted country means and EXCLUDE Türkiye itself.
DROP TABLE IF EXISTS an.tur_position;
WITH ranked AS (
    SELECT  s.var_name, s.[year], s.country_id, s.[value],
            PERCENT_RANK() OVER (PARTITION BY s.var_name, s.[year] ORDER BY s.[value]) AS pct_rank,
            COUNT(*)       OVER (PARTITION BY s.var_name, s.[year])                   AS n_countries
    FROM an.sdg_long AS s
    WHERE s.[year] >= 2000
),
bench AS (
    SELECT  s.var_name, s.[year],
            AVG(CASE WHEN o.country_id IS NOT NULL                  THEN s.[value] END) AS oecd_mean,
            AVG(CASE WHEN c.income_group = N'Upper middle income'   THEN s.[value] END) AS umic_mean,
            COUNT(CASE WHEN o.country_id IS NOT NULL                THEN 1 END)         AS n_oecd,
            COUNT(CASE WHEN c.income_group = N'Upper middle income' THEN 1 END)         AS n_umic
    FROM an.sdg_long AS s
    JOIN raw.wb_country_meta AS c ON c.country_id = s.country_id
    LEFT JOIN an.oecd_members AS o ON o.country_id = s.country_id
    WHERE s.country_id <> 'TUR' AND s.[year] >= 2000
    GROUP BY s.var_name, s.[year]
)
SELECT  r.var_name, r.[year],
        r.[value]                                              AS tur_value,
        r.n_countries,
        r.pct_rank,
        CASE WHEN m.better_when = 'low' THEN 1 - r.pct_rank ELSE r.pct_rank END AS better_rank,
        b.oecd_mean, b.n_oecd, r.[value] - b.oecd_mean         AS tur_gap_oecd,
        b.umic_mean, b.n_umic, r.[value] - b.umic_mean         AS tur_gap_umic
INTO    an.tur_position
FROM    ranked AS r
JOIN    an.indicator_map AS m ON m.var_name = r.var_name
LEFT JOIN bench AS b ON b.var_name = r.var_name AND b.[year] = r.[year]
WHERE   r.country_id = 'TUR';
GO

/* ---------- 5. Report ---------- */
SELECT * FROM an.tur_position ORDER BY var_name, [year];
SELECT * FROM an.country_var_stats WHERE country_id = 'TUR' ORDER BY var_name;
