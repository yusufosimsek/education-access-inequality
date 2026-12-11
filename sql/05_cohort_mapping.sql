/* =====================================================================
   05_cohort_mapping.sql
   Purpose : Link each PISA cycle to the SDG 4 conditions that the tested
             cohort actually went through.

   LOGIC (per country x PISA cycle t)
     birth_year       = t - 16          (PISA tests students aged 15y3m-16y2m)
     start_age        = SE.PRM.AGES in the year the cohort turns 6
     entry_year       = birth_year + start_age
     primary_dur      = SE.PRM.DURA in entry_year
     primary_end_year = entry_year + primary_dur - 1
     lowsec_mid_year  = primary_end_year + 2   (middle of lower secondary; assumes 3 years)

   STAGES and windows (each value = median of SDG 4 values in the window)
     test_window      [t-2, t]                        all access variables
     primary_entry    [entry_year-1, entry_year+1]    rofst_1
     primary_end      [primary_end_year-1, +1]        rofst_1, cr_1
     lower_secondary  [lowsec_mid_year-1, +1]         rofst_2

   Output  : an.cohort_map      one row per country x cycle (the years)
             an.cohort_features one row per country x cycle x stage x variable
   Depends : 03
   Limitation: SDG 4 values describe all children of that age in that year,
             not the tested cohort itself. They approximate the cohort's conditions.
   ===================================================================== */
USE SDG4;
GO

/* ---------- 1. PISA cycles ---------- */
DROP TABLE IF EXISTS an.pisa_cycles;
CREATE TABLE an.pisa_cycles (cycle_year INT PRIMARY KEY);
INSERT INTO an.pisa_cycles VALUES (2000),(2003),(2006),(2009),(2012),(2015),(2018),(2022),(2025);
GO

/* ---------- 2. Cohort years per country x cycle ---------- */
DROP TABLE IF EXISTS an.cohort_map;
SELECT  c.country_id,
        p.cycle_year,
        p.cycle_year - 16                                        AS birth_year,
        ages.[value]                                             AS start_age,
        ages.[year]                                              AS start_age_source_year,
        p.cycle_year - 16 + CAST(ages.[value] AS INT)            AS entry_year,
        dura.[value]                                             AS primary_dur,
        p.cycle_year - 16 + CAST(ages.[value] AS INT)
                         + CAST(dura.[value] AS INT) - 1         AS primary_end_year,
        p.cycle_year - 16 + CAST(ages.[value] AS INT)
                         + CAST(dura.[value] AS INT) + 1         AS lowsec_mid_year,
        CASE WHEN ages.[value] IS NULL THEN 1 ELSE 0 END         AS flag_no_start_age,
        CASE WHEN dura.[value] IS NULL THEN 1 ELSE 0 END         AS flag_no_duration
INTO    an.cohort_map
FROM    raw.wb_country_meta AS c
CROSS JOIN an.pisa_cycles AS p
-- start age: value in the year the cohort turns 6, or the nearest available year (max 3 years away)
OUTER APPLY (
    SELECT TOP (1) a.[value], a.[year]
    FROM raw.wb_prm_ages AS a
    WHERE a.country_id = c.country_id
      AND ABS(a.[year] - (p.cycle_year - 10)) <= 3
    ORDER BY ABS(a.[year] - (p.cycle_year - 10)), a.[year]
) AS ages
-- primary duration: value in the entry year, or the nearest available year (max 3 years away)
OUTER APPLY (
    SELECT TOP (1) d.[value]
    FROM raw.wb_prm_dura AS d
    WHERE d.country_id = c.country_id
      AND ABS(d.[year] - (p.cycle_year - 16 + CAST(ages.[value] AS INT))) <= 3
    ORDER BY ABS(d.[year] - (p.cycle_year - 16 + CAST(ages.[value] AS INT))), d.[year]
) AS dura
WHERE   c.is_aggregate = 0;
GO

/* ---------- 3. Stage windows ---------- */
DROP TABLE IF EXISTS an.cohort_stage_vars;
CREATE TABLE an.cohort_stage_vars (stage VARCHAR(20), var_name VARCHAR(40));
INSERT INTO an.cohort_stage_vars VALUES
('test_window', 'rofst_1'), ('test_window', 'rofst_2'), ('test_window', 'rofst_3'),
('test_window', 'cr_1'),    ('test_window', 'cr_2'),    ('test_window', 'cr_3'),
('test_window', 'ger_tertiary'),
('primary_entry', 'rofst_1'),
('primary_end', 'rofst_1'), ('primary_end', 'cr_1'),
('lower_secondary', 'rofst_2');
GO

DROP TABLE IF EXISTS an.cohort_features;
WITH windows AS (
    SELECT country_id, cycle_year, 'test_window'     AS stage, cycle_year - 2        AS y_from, cycle_year           AS y_to FROM an.cohort_map
    UNION ALL
    SELECT country_id, cycle_year, 'primary_entry',            entry_year - 1,               entry_year + 1               FROM an.cohort_map WHERE entry_year IS NOT NULL
    UNION ALL
    SELECT country_id, cycle_year, 'primary_end',              primary_end_year - 1,         primary_end_year + 1         FROM an.cohort_map WHERE primary_end_year IS NOT NULL
    UNION ALL
    SELECT country_id, cycle_year, 'lower_secondary',          lowsec_mid_year - 1,          lowsec_mid_year + 1          FROM an.cohort_map WHERE lowsec_mid_year IS NOT NULL
),
matched AS (
    SELECT  w.country_id, w.cycle_year, w.stage, w.y_from, w.y_to, sv.var_name,
            s.[value], s.is_estimate
    FROM windows AS w
    JOIN an.cohort_stage_vars AS sv ON sv.stage = w.stage
    JOIN an.sdg_long AS s
      ON s.country_id = w.country_id
     AND s.var_name   = sv.var_name
     AND s.[year] BETWEEN w.y_from AND w.y_to
),
med AS (
    SELECT DISTINCT
            country_id, cycle_year, stage, y_from, y_to, var_name,
            PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY [value])
                OVER (PARTITION BY country_id, cycle_year, stage, var_name) AS value_median
    FROM matched
)
SELECT  m.country_id, m.cycle_year, m.stage, m.y_from, m.y_to, m.var_name,
        m.value_median,
        COUNT(*)                         AS n_obs_window,
        SUM(1 - x.is_estimate)           AS n_real_window,
        AVG(1.0 * x.is_estimate)         AS share_estimated
INTO    an.cohort_features
FROM    med AS m
JOIN    matched AS x
  ON x.country_id = m.country_id AND x.cycle_year = m.cycle_year
 AND x.stage = m.stage AND x.var_name = m.var_name
GROUP BY m.country_id, m.cycle_year, m.stage, m.y_from, m.y_to, m.var_name, m.value_median;
GO

/* ---------- 4. Report ---------- */
SELECT * FROM an.cohort_map      WHERE country_id = 'TUR' ORDER BY cycle_year;
SELECT * FROM an.cohort_features WHERE country_id = 'TUR' ORDER BY cycle_year, stage, var_name;
