import csv, json
import apache_beam as beam
from classify import classify

def enrich(line):
    ticket_id, text = next(csv.reader([line]))
    row = {"ticket_id": int(ticket_id), "ticket_text": text, **classify(text)}
    return json.dumps(row)

with beam.Pipeline() as p:
    (p
     | "Read" >> beam.io.ReadFromText("tickets.csv", skip_header_lines=1)
     | "Classify" >> beam.Map(enrich)
     | "Write" >> beam.io.WriteToText("/tmp/enriched", file_name_suffix=".jsonl"))
