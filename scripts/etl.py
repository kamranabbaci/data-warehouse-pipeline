from extract import fetch_jobs
from transform import transform_data
from load import load_data
import psycopg2

def create_tables():
    conn = psycopg2.connect(
        host="localhost",
        database="jobs_db",
        user="postgres",
        password="1234"
    )
    cur = conn.cursor()

    with open("sql/schema.sql", "r") as f:
        cur.execute(f.read())

    conn.commit()
    cur.close()
    conn.close()

def run_pipeline():
    create_tables()
    jobs = fetch_jobs()
    dim_company, dim_location, fact_jobs = transform_data(jobs)
    load_data(dim_company, dim_location, fact_jobs)

if __name__ == "__main__":
    run_pipeline()