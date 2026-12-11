/* =====================================================================
   03_build_panel.sql
   Purpose : Build the country-year analysis panel, 2000-2025.
             an.sdg_long   : one row per country x year x variable, with flags
             an.panel_wide : one row per country x year, one column per variable,
                             plus GDP and country groups from the World Bank
   Scope   : Countries only (World Bank aggregates removed). an.panel_wide covers
             2000-2025; an.sdg_long also keeps 1990-1999 because the cohorts tested
             in PISA 2000-2009 entered primary school in the 1990s (see script 05).
   Depends : 01, 02 (with verified codes)
   ===================================================================== */
USE SDG4;
GO

/* ---------- 1. Long table with quality flags ---------- */
DROP TABLE IF EXISTS an.sdg_long;
SELECT  n.country_id,
        n.[year],
        m.var_name,
        m.var_group,
        m.edu_level,
        CASE WHEN n.magnitude = 'NIL' THEN 0.0 ELSE n.[value] END          AS [value],
        CASE WHEN n.qualifier IN ('UIS_EST', 'NAT_EST') THEN 1 ELSE 0 END    AS is_estimate,
        CASE WHEN n.magnitude = 'NIL' THEN 1 ELSE 0 END                      AS is_true_zero,
        n.qualifier
INTO    an.sdg_long
FROM    raw.sdg_national AS n
JOIN    an.indicator_map AS m   ON m.indicator_id = n.indicator_id
JOIN    raw.wb_country_meta AS c ON c.country_id = n.country_id AND c.is_aggregate = 0
WHERE   n.[year] BETWEEN 1990 AND 2025   -- 1990s kept ONLY for cohort stages of early PISA cycles (script 05);
  AND  (n.[value] IS NOT NULL OR n.magnitude = 'NIL');   -- the panel and all other analysis use 2000-2025

CREATE UNIQUE CLUSTERED INDEX ix_sdg_long ON an.sdg_long (var_name, country_id, [year]);
-- The unique index doubles as a check: it fails if a country-year-variable appears twice.
GO

/* ---------- 2. Wide panel ---------- */
DROP TABLE IF EXISTS an.panel_wide;

WITH years AS (                               -- full 2000-2025 grid, so missing years stay visible as NULL
    SELECT TOP (26) 1999 + ROW_NUMBER() OVER (ORDER BY (SELECT NULL)) AS [year]
    FROM sys.all_objects
),
grid AS (
    SELECT c.country_id, c.country_name, c.region, c.income_group, y.[year]
    FROM raw.wb_country_meta AS c
    CROSS JOIN years AS y
    WHERE c.is_aggregate = 0
)
SELECT  g.country_id, g.country_name, g.region, g.income_group, g.[year],
        -- access
        MAX(CASE WHEN s.var_name = 'rofst_1'          THEN s.[value] END) AS rofst_1,
        MAX(CASE WHEN s.var_name = 'rofst_2'          THEN s.[value] END) AS rofst_2,
        MAX(CASE WHEN s.var_name = 'rofst_3'          THEN s.[value] END) AS rofst_3,
        MAX(CASE WHEN s.var_name = 'cr_1'             THEN s.[value] END) AS cr_1,
        MAX(CASE WHEN s.var_name = 'cr_2'             THEN s.[value] END) AS cr_2,
        MAX(CASE WHEN s.var_name = 'cr_3'             THEN s.[value] END) AS cr_3,
        MAX(CASE WHEN s.var_name = 'ger_tertiary'     THEN s.[value] END) AS ger_tertiary,
        MAX(CASE WHEN s.var_name = 'ea_upsec_25plus'  THEN s.[value] END) AS ea_upsec_25plus,
        -- equity
        MAX(CASE WHEN s.var_name = 'cr_1_q1'          THEN s.[value] END) AS cr_1_q1,
        MAX(CASE WHEN s.var_name = 'cr_1_q5'          THEN s.[value] END) AS cr_1_q5,
        MAX(CASE WHEN s.var_name = 'cr_2_q1'          THEN s.[value] END) AS cr_2_q1,
        MAX(CASE WHEN s.var_name = 'cr_2_q5'          THEN s.[value] END) AS cr_2_q5,
        MAX(CASE WHEN s.var_name = 'cr_3_q1'          THEN s.[value] END) AS cr_3_q1,
        MAX(CASE WHEN s.var_name = 'cr_3_q5'          THEN s.[value] END) AS cr_3_q5,
        MAX(CASE WHEN s.var_name = 'cr_1_wpia'        THEN s.[value] END) AS cr_1_wpia,
        MAX(CASE WHEN s.var_name = 'cr_2_wpia'        THEN s.[value] END) AS cr_2_wpia,
        MAX(CASE WHEN s.var_name = 'cr_3_wpia'        THEN s.[value] END) AS cr_3_wpia,
        MAX(CASE WHEN s.var_name = 'cr_3_gpia'        THEN s.[value] END) AS cr_3_gpia,
        MAX(CASE WHEN s.var_name = 'cr_3_lpia'        THEN s.[value] END) AS cr_3_lpia,
        -- learning
        MAX(CASE WHEN s.var_name = 'prof_read_prim'   THEN s.[value] END) AS prof_read_prim,
        MAX(CASE WHEN s.var_name = 'prof_math_prim'   THEN s.[value] END) AS prof_math_prim,
        MAX(CASE WHEN s.var_name = 'prof_read_lowsec' THEN s.[value] END) AS prof_read_lowsec,
        MAX(CASE WHEN s.var_name = 'prof_math_lowsec' THEN s.[value] END) AS prof_math_lowsec,
        -- gender (plan_update B2)
        MAX(CASE WHEN s.var_name = 'cr_1_f'            THEN s.[value] END) AS cr_1_f,
        MAX(CASE WHEN s.var_name = 'cr_1_m'            THEN s.[value] END) AS cr_1_m,
        MAX(CASE WHEN s.var_name = 'cr_2_f'            THEN s.[value] END) AS cr_2_f,
        MAX(CASE WHEN s.var_name = 'cr_2_m'            THEN s.[value] END) AS cr_2_m,
        MAX(CASE WHEN s.var_name = 'cr_3_f'            THEN s.[value] END) AS cr_3_f,
        MAX(CASE WHEN s.var_name = 'cr_3_m'            THEN s.[value] END) AS cr_3_m,
        MAX(CASE WHEN s.var_name = 'cr_1_gpia'         THEN s.[value] END) AS cr_1_gpia,
        MAX(CASE WHEN s.var_name = 'cr_2_gpia'         THEN s.[value] END) AS cr_2_gpia,
        MAX(CASE WHEN s.var_name = 'cr_1_q1_f'         THEN s.[value] END) AS cr_1_q1_f,
        MAX(CASE WHEN s.var_name = 'cr_1_q1_m'         THEN s.[value] END) AS cr_1_q1_m,
        MAX(CASE WHEN s.var_name = 'cr_1_q5_f'         THEN s.[value] END) AS cr_1_q5_f,
        MAX(CASE WHEN s.var_name = 'cr_1_q5_m'         THEN s.[value] END) AS cr_1_q5_m,
        MAX(CASE WHEN s.var_name = 'cr_2_q1_f'         THEN s.[value] END) AS cr_2_q1_f,
        MAX(CASE WHEN s.var_name = 'cr_2_q1_m'         THEN s.[value] END) AS cr_2_q1_m,
        MAX(CASE WHEN s.var_name = 'cr_2_q5_f'         THEN s.[value] END) AS cr_2_q5_f,
        MAX(CASE WHEN s.var_name = 'cr_2_q5_m'         THEN s.[value] END) AS cr_2_q5_m,
        MAX(CASE WHEN s.var_name = 'cr_3_q1_f'         THEN s.[value] END) AS cr_3_q1_f,
        MAX(CASE WHEN s.var_name = 'cr_3_q1_m'         THEN s.[value] END) AS cr_3_q1_m,
        MAX(CASE WHEN s.var_name = 'cr_3_q5_f'         THEN s.[value] END) AS cr_3_q5_f,
        MAX(CASE WHEN s.var_name = 'cr_3_q5_m'         THEN s.[value] END) AS cr_3_q5_m,
        -- quality: how many values in this row are estimates
        SUM(ISNULL(s.is_estimate, 0))                                      AS n_estimated_in_row,
        COUNT(s.var_name)                                                  AS n_values_in_row,
        -- economy
        MAX(gdp.[value])                                                   AS gdp_pc_ppp
INTO    an.panel_wide
FROM    grid AS g
LEFT JOIN an.sdg_long AS s  ON s.country_id = g.country_id AND s.[year] = g.[year]
LEFT JOIN raw.wb_gdp  AS gdp ON gdp.country_id = g.country_id AND gdp.[year] = g.[year]
GROUP BY g.country_id, g.country_name, g.region, g.income_group, g.[year];

CREATE UNIQUE CLUSTERED INDEX ix_panel_wide ON an.panel_wide (country_id, [year]);
GO

/* ---------- 3. Report ---------- */
SELECT COUNT(*) AS n_rows, COUNT(DISTINCT country_id) AS n_countries,
       MIN([year]) AS first_year, MAX([year]) AS last_year
FROM an.panel_wide;          -- expected: 217 countries x 26 years = 5,642 rows

SELECT * FROM an.panel_wide WHERE country_id = 'TUR' ORDER BY [year];
