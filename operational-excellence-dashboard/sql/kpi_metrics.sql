-- KPI metrics sample
SELECT
    system_name,
    AVG(time_to_resolve) AS avg_time_to_resolve,
    SUM(CASE WHEN sla_breached THEN 1 ELSE 0 END) AS sla_breaches
FROM incident_metrics
GROUP BY system_name;
