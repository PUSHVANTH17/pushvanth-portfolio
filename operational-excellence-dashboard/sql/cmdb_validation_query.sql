-- CMDB validation example query (Snowflake / ANSI SQL)
SELECT
    system_name,
    COUNT(*) AS total_records,
    SUM(CASE WHEN owner IS NULL THEN 1 ELSE 0 END) AS missing_owners,
    SUM(CASE WHEN last_updated < DATEADD(month, -6, CURRENT_DATE) THEN 1 ELSE 0 END) AS stale_records
FROM cmdb
GROUP BY system_name;
