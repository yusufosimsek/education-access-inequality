/* =====================================================================
   02_indicator_map.sql
   Purpose : Map project variable names to UIS indicator codes.
             The codes below are BEST GUESSES based on the UIS naming pattern
             (PREFIX.LEVEL.BREAKDOWN). They must be verified against
             raw.sdg_label before scripts 03-06 are run.

   WORKFLOW
   Step A  Run the discovery query (section 1) and read the labels.
   Step B  Fix any wrong code in section 2 and re-run this script.
   Step C  Section 3 must return 0 rows (every mapped code exists).
   ===================================================================== */
USE SDG4;
GO

/* ---------- 1. Discovery: candidate codes with coverage since 2000 ---------- */
SELECT  l.indicator_id,
        l.indicator_label,
        COUNT(n.[value])               AS n_values_2000plus,
        COUNT(DISTINCT n.country_id)   AS n_countries,
        MIN(n.[year])                  AS first_year,
        MAX(n.[year])                  AS last_year
FROM raw.sdg_label AS l
LEFT JOIN raw.sdg_national AS n
       ON n.indicator_id = l.indicator_id
      AND n.[year] >= 2000
WHERE  (   l.indicator_id LIKE 'ROFST.[123]%'          -- out-of-school rate
        OR l.indicator_id LIKE 'CR.[123]'               -- completion rate, total
        OR l.indicator_id LIKE 'CR.[123].Q[15]'         -- completion, poorest / richest quintile
        OR l.indicator_id LIKE 'CR.[123].%PIA'          -- completion parity indices
        OR l.indicator_id LIKE 'GER.5T8%'               -- tertiary gross enrolment
        OR l.indicator_id LIKE 'EA.3T8%'                -- attainment: at least upper secondary
        OR l.indicator_id LIKE 'READ.%' OR l.indicator_id LIKE 'MATH.%'   -- minimum proficiency
        OR l.indicator_id LIKE 'CR.[123].[FM]'          -- completion by sex (plan_update B2)
        OR l.indicator_id LIKE 'CR.[123].Q[15].[FM]')   -- completion, wealth x sex intersection
GROUP BY l.indicator_id, l.indicator_label
ORDER BY l.indicator_id;
GO

/* ---------- 2. Mapping table ---------- */
DROP TABLE IF EXISTS an.indicator_map;
CREATE TABLE an.indicator_map (
    var_name     VARCHAR(40) NOT NULL PRIMARY KEY,
    indicator_id VARCHAR(80) NOT NULL,
    var_group    VARCHAR(20) NOT NULL,   -- access / equity / learning / gender
    edu_level    VARCHAR(20) NULL,       -- primary / lowsec / upsec / tertiary
    better_when  VARCHAR(5)  NOT NULL,   -- 'high' or 'low' (direction of improvement)
    data_source  VARCHAR(20) NOT NULL    -- admin (annual) / survey (sparse) / assessment
);

INSERT INTO an.indicator_map (var_name, indicator_id, var_group, edu_level, better_when, data_source) VALUES
-- access
('rofst_1',          'ROFST.1.CP',      'access',   'primary',  'low',  'admin'),
('rofst_2',          'ROFST.2.CP',      'access',   'lowsec',   'low',  'admin'),
('rofst_3',          'ROFST.3.CP',      'access',   'upsec',    'low',  'admin'),
('cr_1',             'CR.1',            'access',   'primary',  'high', 'survey'),
('cr_2',             'CR.2',            'access',   'lowsec',   'high', 'survey'),
('cr_3',             'CR.3',            'access',   'upsec',    'high', 'survey'),
('ger_tertiary',     'GER.5T8',         'access',   'tertiary', 'high', 'admin'),
('ea_upsec_25plus',  'EA.3T8.AG25T99',  'access',   'upsec',    'high', 'survey'),
-- equity (wealth, sex, location)
('cr_1_q1',          'CR.1.Q1',         'equity',   'primary',  'high', 'survey'),
('cr_1_q5',          'CR.1.Q5',         'equity',   'primary',  'high', 'survey'),
('cr_2_q1',          'CR.2.Q1',         'equity',   'lowsec',   'high', 'survey'),
('cr_2_q5',          'CR.2.Q5',         'equity',   'lowsec',   'high', 'survey'),
('cr_3_q1',          'CR.3.Q1',         'equity',   'upsec',    'high', 'survey'),
('cr_3_q5',          'CR.3.Q5',         'equity',   'upsec',    'high', 'survey'),
('cr_1_wpia',        'CR.1.WPIA',       'equity',   'primary',  'high', 'survey'),
('cr_2_wpia',        'CR.2.WPIA',       'equity',   'lowsec',   'high', 'survey'),
('cr_3_wpia',        'CR.3.WPIA',       'equity',   'upsec',    'high', 'survey'),
('cr_3_gpia',        'CR.3.GPIA',       'equity',   'upsec',    'high', 'survey'),
('cr_3_lpia',        'CR.3.LPIA',       'equity',   'upsec',    'high', 'survey'),
-- learning
('prof_read_prim',   'READ.PRIMARY',    'learning', 'primary',  'high', 'assessment'),
('prof_math_prim',   'MATH.PRIMARY',    'learning', 'primary',  'high', 'assessment'),
('prof_read_lowsec', 'READ.LOWERSEC',   'learning', 'lowsec',   'high', 'assessment'),
('prof_math_lowsec', 'MATH.LOWERSEC',   'learning', 'lowsec',   'high', 'assessment'),
-- gender (plan_update B2; exploratory, exploration set only). Codes verified 2026-12-11.
('cr_1_f',           'CR.1.F',          'gender',   'primary',  'high', 'survey'),
('cr_1_m',           'CR.1.M',          'gender',   'primary',  'high', 'survey'),
('cr_2_f',           'CR.2.F',          'gender',   'lowsec',   'high', 'survey'),
('cr_2_m',           'CR.2.M',          'gender',   'lowsec',   'high', 'survey'),
('cr_3_f',           'CR.3.F',          'gender',   'upsec',    'high', 'survey'),
('cr_3_m',           'CR.3.M',          'gender',   'upsec',    'high', 'survey'),
('cr_1_gpia',        'CR.1.GPIA',       'gender',   'primary',  'high', 'survey'),
('cr_2_gpia',        'CR.2.GPIA',       'gender',   'lowsec',   'high', 'survey'),
('cr_1_q1_f',        'CR.1.Q1.F',       'gender',   'primary',  'high', 'survey'),
('cr_1_q1_m',        'CR.1.Q1.M',       'gender',   'primary',  'high', 'survey'),
('cr_1_q5_f',        'CR.1.Q5.F',       'gender',   'primary',  'high', 'survey'),
('cr_1_q5_m',        'CR.1.Q5.M',       'gender',   'primary',  'high', 'survey'),
('cr_2_q1_f',        'CR.2.Q1.F',       'gender',   'lowsec',   'high', 'survey'),
('cr_2_q1_m',        'CR.2.Q1.M',       'gender',   'lowsec',   'high', 'survey'),
('cr_2_q5_f',        'CR.2.Q5.F',       'gender',   'lowsec',   'high', 'survey'),
('cr_2_q5_m',        'CR.2.Q5.M',       'gender',   'lowsec',   'high', 'survey'),
('cr_3_q1_f',        'CR.3.Q1.F',       'gender',   'upsec',    'high', 'survey'),
('cr_3_q1_m',        'CR.3.Q1.M',       'gender',   'upsec',    'high', 'survey'),
('cr_3_q5_f',        'CR.3.Q5.F',       'gender',   'upsec',    'high', 'survey'),
('cr_3_q5_m',        'CR.3.Q5.M',       'gender',   'upsec',    'high', 'survey');
GO

/* ---------- 3. Verification: mapped codes that do NOT exist in the data ---------- */
SELECT m.var_name, m.indicator_id AS missing_code
FROM an.indicator_map AS m
WHERE NOT EXISTS (SELECT 1 FROM raw.sdg_label AS l WHERE l.indicator_id = m.indicator_id);
-- Must return 0 rows before moving on. Fix codes in section 2 using section 1 output.
