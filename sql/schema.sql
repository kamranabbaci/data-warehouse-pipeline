CREATE TABLE IF NOT EXISTS dim_company (
    company_id INT PRIMARY KEY,
    company_name TEXT
);

CREATE TABLE IF NOT EXISTS dim_location (
    location_id INT PRIMARY KEY,
    location TEXT
);

CREATE TABLE IF NOT EXISTS fact_jobs (
    job_id SERIAL PRIMARY KEY,
    company_id INT,
    location_id INT,
    date_posted DATE,
    FOREIGN KEY (company_id) REFERENCES dim_company(company_id),
    FOREIGN KEY (location_id) REFERENCES dim_location(location_id)
);