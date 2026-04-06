import pandas as pd

def transform_data(jobs):
    df = pd.DataFrame(jobs)

    df.dropna(inplace=True)
    df['date'] = pd.to_datetime(df['date'])

    # Create dimension tables
    dim_company = df[['company']].drop_duplicates().reset_index(drop=True)
    dim_company['company_id'] = dim_company.index + 1

    dim_location = df[['location']].drop_duplicates().reset_index(drop=True)
    dim_location['location_id'] = dim_location.index + 1

    # Create fact table
    fact_jobs = df.merge(dim_company, on='company') \
                  .merge(dim_location, on='location')

    fact_jobs = fact_jobs[['company_id', 'location_id', 'date']]

    return dim_company, dim_location, fact_jobs