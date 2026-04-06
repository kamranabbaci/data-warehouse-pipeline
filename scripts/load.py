import psycopg2

def load_data(dim_company, dim_location, fact_jobs):
    conn = psycopg2.connect(
        host="localhost",
        database="jobs_db",
        user="postgres",
        password="1234"
    )
    cur = conn.cursor()

    # Insert companies
    for _, row in dim_company.iterrows():
        cur.execute("""
            INSERT INTO dim_company (company_id, company_name)
            VALUES (%s, %s)
            ON CONFLICT (company_id) DO NOTHING
        """, (row['company_id'], row['company']))

    # Insert locations
    for _, row in dim_location.iterrows():
        cur.execute("""
            INSERT INTO dim_location (location_id, location)
            VALUES (%s, %s)
            ON CONFLICT (location_id) DO NOTHING
        """, (row['location_id'], row['location']))

    # Insert fact table
    for _, row in fact_jobs.iterrows():
        cur.execute("""
            INSERT INTO fact_jobs (company_id, location_id, date_posted)
            VALUES (%s, %s, %s)
        """, tuple(row))

    conn.commit()
    cur.close()
    conn.close()