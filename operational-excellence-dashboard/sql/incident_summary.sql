-- Incident summary example
SELECT
    DATE_TRUNC('day', created_at) AS day,
    COUNT(*) AS total_incidents,
    SUM(CASE WHEN priority IN ('1','P1') THEN 1 ELSE 0 END) AS p1_count
FROM incidents
WHERE created_at >= DATEADD(month, -3, CURRENT_DATE)
GROUP BY day
ORDER BY day;
