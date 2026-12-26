import json, os
from google.cloud import bigquery, pubsub_v1
from classify import classify, MODEL

project = os.environ["GCP_PROJECT_ID"]
bq = bigquery.Client(project=project)
sub = pubsub_v1.SubscriberClient()
path = sub.subscription_path(project, "tickets-sub")

fields = ["ticket_text", "category", "priority", "status", "model"]
schema = [bigquery.SchemaField("ticket_id", "INTEGER")]
schema += [bigquery.SchemaField(f, "STRING") for f in fields]
config = bigquery.LoadJobConfig(schema=schema, write_disposition="WRITE_APPEND")

response = sub.pull(request={"subscription": path, "max_messages": 10}, timeout=30)
for m in response.received_messages:
    ticket = json.loads(m.message.data)
    row = {**ticket, **classify(ticket["ticket_text"]),
           "model": "mock" if os.getenv("MOCK") else MODEL}
    bq.load_table_from_json([row], "support.streamed_tickets",
                            job_config=config).result()
    sub.acknowledge(request={"subscription": path, "ack_ids": [m.ack_id]})
    print("Saved ticket", ticket["ticket_id"])
