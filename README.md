# AI Support Ticket Pipeline

Classifies support tickets with Claude on Google Cloud and stores results in BigQuery.

Flow: raw_tickets (BigQuery) -> Python + Claude -> validation -> enriched_tickets

## Run
Needs a `support.raw_tickets` table (sample data: tickets.csv).

    pip install -r requirements.txt
    export GCP_PROJECT_ID="your-project-id"
    MOCK=1 python enrich.py

## Status
Tested end to end in mock mode. Live Claude results are pending model quota.

## Next
Pub/Sub and Dataflow streaming, tests, dashboard, cost tracking.
