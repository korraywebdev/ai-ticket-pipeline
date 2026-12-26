import os
from google.cloud import bigquery
from classify import classify, MODEL

bq = bigquery.Client(project=os.environ["GCP_PROJECT_ID"])
rows = bq.query("SELECT ticket_id, ticket_text FROM support.raw_tickets").result()

output = [{**dict(r), **classify(r["ticket_text"]),
           "model": "mock" if os.getenv("MOCK") else MODEL} for r in rows]

config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE", autodetect=True)
bq.load_table_from_json(output, "support.enriched_tickets", job_config=config).result()
print(f"Loaded {len(output)} rows")
