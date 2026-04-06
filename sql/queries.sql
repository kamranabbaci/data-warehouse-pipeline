-- Jobs per company
SELECT c.company_name, COUNT(*) AS total_jobs
FROM fact_jobs f
JOIN dim_company c ON f.company_id = c.company_id
GROUP BY c.company_name
ORDER BY total_jobs DESC;

-- Jobs per location
SELECT l.location, COUNT(*) AS total_jobs
FROM fact_jobs f
JOIN dim_location l ON f.location_id = l.location_id
GROUP BY l.location;

-- Jobs per day
SELECT date_posted, COUNT(*) 
FROM fact_jobs
GROUP BY date_posted;