-- Run against clinic_daily table imported from clinic_daily_synthetic.csv. SQLite-compatible.

SELECT clinic, SUM(scheduled) AS scheduled, SUM(completed) AS completed,
ROUND(1.0*SUM(completed)/NULLIF(SUM(capacity),0),4) AS completed_utilization,
ROUND(1.0*SUM(cancelled+no_show)/NULLIF(SUM(scheduled),0),4) AS missed_rate
FROM clinic_daily GROUP BY clinic ORDER BY missed_rate DESC;
