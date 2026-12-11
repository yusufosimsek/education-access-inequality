/* =====================================================================
   06_quality_checks.sql
   Purpose : Checks to run after 01-05. Each block says what a healthy result
             looks like. Save the outputs; they feed the "Data" section of the report.
   ===================================================================== */
USE SDG4;
GO

/* 1. Country codes: UIS countries that did not match a World Bank country
      (these rows were dropped in script 03). Expect a short list of territories. */
SELECT DISTINCT n.country_id
FROM raw.sdg_national AS n
LEFT JOIN raw.wb_country_meta AS c ON c.country_id = n.country_id
WHERE c.country_id IS NULL
ORDER BY n.country_id;

/* 2. Coverage per variable, 2000-2025: how usable is each one? */
SELECT  s.var_name, m.data_source,
        COUNT(DISTINCT s.country_id)                 AS n_countries,
        COUNT(*)                                     AS n_values,
        CAST(AVG(1.0 * s.is_estimate) AS DECIMAL(4,2)) AS share_estimated,
        MIN(s.[year])                                AS first_year,
        MAX(s.[year])                                AS last_year
FROM an.sdg_long AS s
JOIN an.indicator_map AS m ON m.var_name = s.var_name
WHERE s.[year] >= 2000
GROUP BY s.var_name, m.data_source
ORDER BY m.data_source, s.var_name;

/* 3. Value ranges: rates must be 0-100, parity indices roughly 0-2. Expect 0 rows.
      ger_tertiary is excluded: gross enrolment ratios can legitimately exceed 100. */
SELECT var_name, country_id, [year], [value]
FROM an.sdg_long
WHERE (var_name LIKE '%pia' AND ([value] < 0 OR [value] > 2))
   OR (var_name NOT LIKE '%pia' AND var_name <> 'ger_tertiary' AND ([value] < 0 OR [value] > 100));

/* 4. Wealth gap sanity: richest below poorest is possible but rare. Review the list. */
SELECT country_id, [year], cr_3_q1, cr_3_q5, gap_abs_3
FROM an.v_panel_derived
WHERE gap_abs_3 < 0
ORDER BY gap_abs_3;

/* 5. Cohort mapping completeness per cycle */
SELECT  cycle_year,
        COUNT(*)                     AS n_countries,
        SUM(flag_no_start_age)       AS missing_start_age,
        SUM(flag_no_duration)        AS missing_duration
FROM an.cohort_map
GROUP BY cycle_year
ORDER BY cycle_year;

/* 6. Countries whose official school entry age changed (affects cohort timing) */
SELECT country_id,
       MIN([value]) AS min_start_age,
       MAX([value]) AS max_start_age
FROM raw.wb_prm_ages
WHERE [year] >= 1990
GROUP BY country_id
HAVING MIN([value]) <> MAX([value])
ORDER BY country_id;

/* 7. Cohort features: how many windows rest on a single value or only on estimates */
SELECT  stage,
        COUNT(*)                                          AS n_windows,
        SUM(CASE WHEN n_obs_window = 1 THEN 1 ELSE 0 END) AS single_value,
        SUM(CASE WHEN n_real_window = 0 THEN 1 ELSE 0 END) AS estimates_only
FROM an.cohort_features
GROUP BY stage;
