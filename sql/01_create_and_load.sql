/* =====================================================================
   01_create_and_load.sql
   Project : sdg-4EducationAnalysis
   Purpose : Create schemas and load raw sources into SQL Server.
             - raw.sdg_national  : UNESCO UIS SDG 4 national data (Feb 2026 release)
             - raw.sdg_label     : UIS indicator labels
             - raw.wb_*          : World Bank WDI series, already converted to long
                                   format by python/wb_wide_to_long.py
   Schemas : raw = untouched source data, an = analysis tables (scripts 02-06)
   Re-run  : Safe. Every table is dropped and reloaded.

   BEFORE RUNNING
   1. Set @raw_dir and @proc_dir below to your own folders (keep the trailing \).
   2. Check that SDG_LABEL.csv has exactly 2 columns (INDICATOR_ID, label).
      If it has more, add columns to raw.sdg_label in the same order.
   3. SE.PRM.DURA is optional for now; if the file is missing the load is
      skipped with a message and script 05 will flag cohorts without duration.
   ===================================================================== */
USE SDG4;
GO

IF SCHEMA_ID('raw') IS NULL EXEC('CREATE SCHEMA raw');
IF SCHEMA_ID('an')  IS NULL EXEC('CREATE SCHEMA an');
GO

/* ---------- Table definitions ---------- */
DROP TABLE IF EXISTS raw.sdg_national;
CREATE TABLE raw.sdg_national (
    indicator_id VARCHAR(80)  NOT NULL,
    country_id   VARCHAR(10)  NOT NULL,
    [year]       INT          NOT NULL,
    [value]      FLOAT        NULL,
    magnitude    VARCHAR(20)  NULL,   -- NIL = true zero
    qualifier    VARCHAR(20)  NULL    -- UIS_EST / NAT_EST = estimate
);

DROP TABLE IF EXISTS raw.sdg_regional;      -- UIS regional aggregates (plan_update B3)
CREATE TABLE raw.sdg_regional (
    indicator_id VARCHAR(80)   NOT NULL,
    region_id    NVARCHAR(200) NOT NULL,   -- e.g. 'WB: Low income (July 2025)'
    [year]       INT           NOT NULL,
    [value]      FLOAT         NULL,
    magnitude    VARCHAR(20)   NULL,
    qualifier    VARCHAR(20)   NULL
);

DROP TABLE IF EXISTS raw.sdg_label;
CREATE TABLE raw.sdg_label (
    indicator_id    VARCHAR(80)    NOT NULL,
    indicator_label NVARCHAR(1000) NULL
);

DROP TABLE IF EXISTS raw.wb_country_meta;
CREATE TABLE raw.wb_country_meta (
    country_id   VARCHAR(10)   NOT NULL,
    country_name NVARCHAR(200) NULL,
    region       NVARCHAR(100) NULL,
    income_group NVARCHAR(50)  NULL,
    is_aggregate BIT           NOT NULL  -- 1 = regional/income aggregate, not a country
);

DROP TABLE IF EXISTS raw.wb_gdp;          -- NY.GDP.PCAP.PP.KD : GDP per capita, PPP (constant intl $)
DROP TABLE IF EXISTS raw.wb_prm_ages;     -- SE.PRM.AGES       : primary school starting age
DROP TABLE IF EXISTS raw.wb_prm_dura;     -- SE.PRM.DURA       : primary education duration (years)
CREATE TABLE raw.wb_gdp      (country_id VARCHAR(10) NOT NULL, indicator_code VARCHAR(40), [year] INT NOT NULL, [value] FLOAT);
CREATE TABLE raw.wb_prm_ages (country_id VARCHAR(10) NOT NULL, indicator_code VARCHAR(40), [year] INT NOT NULL, [value] FLOAT);
CREATE TABLE raw.wb_prm_dura (country_id VARCHAR(10) NOT NULL, indicator_code VARCHAR(40), [year] INT NOT NULL, [value] FLOAT);
GO

/* ---------- Load ---------- */
DECLARE @raw_dir  NVARCHAR(400) = N'C:\CHANGE_ME\sdg-4EducationAnalysis\data\raw\';
DECLARE @proc_dir NVARCHAR(400) = N'C:\CHANGE_ME\sdg-4EducationAnalysis\data\processed\';
DECLARE @opts     NVARCHAR(200) = N' WITH (FORMAT = ''CSV'', FIRSTROW = 2, CODEPAGE = ''65001'', KEEPNULLS, TABLOCK);';
DECLARE @sql      NVARCHAR(MAX);

SET @sql = N'BULK INSERT raw.sdg_national FROM ''' + @raw_dir + N'SDG_DATA_NATIONAL.csv''' + @opts;
EXEC sp_executesql @sql;

SET @sql = N'BULK INSERT raw.sdg_regional FROM ''' + @raw_dir + N'SDG_DATA_REGIONAL.csv''' + @opts;
EXEC sp_executesql @sql;

SET @sql = N'BULK INSERT raw.sdg_label FROM ''' + @raw_dir + N'SDG_LABEL.csv''' + @opts;
EXEC sp_executesql @sql;

SET @sql = N'BULK INSERT raw.wb_country_meta FROM ''' + @proc_dir + N'wb_country_meta.csv''' + @opts;
EXEC sp_executesql @sql;

SET @sql = N'BULK INSERT raw.wb_gdp FROM ''' + @proc_dir + N'wb_ny_gdp_pcap_pp_kd_long.csv''' + @opts;
EXEC sp_executesql @sql;

SET @sql = N'BULK INSERT raw.wb_prm_ages FROM ''' + @proc_dir + N'wb_se_prm_ages_long.csv''' + @opts;
EXEC sp_executesql @sql;

BEGIN TRY
    SET @sql = N'BULK INSERT raw.wb_prm_dura FROM ''' + @proc_dir + N'wb_se_prm_dura_long.csv''' + @opts;
    EXEC sp_executesql @sql;
END TRY
BEGIN CATCH
    PRINT 'SE.PRM.DURA file not found - skipped. Cohort stages after primary entry will be NULL.';
END CATCH;
GO

/* ---------- Quick load report ---------- */
SELECT 'raw.sdg_national'   AS table_name, COUNT(*) AS n_rows FROM raw.sdg_national
UNION ALL SELECT 'raw.sdg_regional',    COUNT(*) FROM raw.sdg_regional
UNION ALL SELECT 'raw.sdg_label',       COUNT(*) FROM raw.sdg_label
UNION ALL SELECT 'raw.wb_country_meta', COUNT(*) FROM raw.wb_country_meta
UNION ALL SELECT 'raw.wb_gdp',          COUNT(*) FROM raw.wb_gdp
UNION ALL SELECT 'raw.wb_prm_ages',     COUNT(*) FROM raw.wb_prm_ages
UNION ALL SELECT 'raw.wb_prm_dura',     COUNT(*) FROM raw.wb_prm_dura;
-- Expected (Dec 2026 files): sdg_national ~1.46M, sdg_regional 542,052, wb_country_meta 265, wb_gdp 8,705, wb_prm_ages 11,539
