CREATE OR REPLACE VIEW support.latest_tickets AS
SELECT * FROM support.streamed_tickets
WHERE TRUE
QUALIFY ROW_NUMBER() OVER (PARTITION BY ticket_id ORDER BY model = 'mock') = 1;
