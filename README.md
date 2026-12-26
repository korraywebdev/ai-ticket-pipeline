# AI Support Ticket Pipeline

Classifies support tickets and stores the results in BigQuery. Built for Claude on Google Cloud.

## Flows
- Batch: BigQuery -> Python -> validation -> BigQuery
- Messaging: Pub/Sub -> Python -> validation -> BigQuery -> dedup view
- Local Apache Beam: CSV -> classify -> JSON lines

## Run
Needs a `support.raw_tickets` table (sample data: tickets.csv).

    pip install -r requirements.txt
    export GCP_PROJECT_ID="your-project-id"
    MOCK=1 python enrich.py
    python -m unittest

## Status
Runs in mock mode (fixed fake labels). Claude calls are implemented but have not
succeeded yet, because the model quota request was refused.

## Future work
Dataflow deployment, dead-letter handling, batch loads, dashboard, cost tracking.
