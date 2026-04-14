# ingestion/kafka_producer.py
import json, time, csv
from kafka import KafkaProducer
from kafka.errors import KafkaError
 
BOOTSTRAP_SERVERS = ['localhost:9092']
TOPIC = 'retail.sales.transactions'
CSV_PATH = 'mock_data/output/transactions.csv'
RATE_PER_SECOND = 500  # simulate ~500 msgs/sec
 
producer = KafkaProducer(
    bootstrap_servers=BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
    # Idempotent producer prevents duplicate messages on retry
    enable_idempotence=True,
    acks='all',            # Wait for all replicas to acknowledge
    retries=3,
    max_in_flight_requests_per_connection=1,
)
 
def on_success(record_metadata):
    pass  # topic, partition, offset available here
 
def on_error(exc):
    print(f'Message delivery failed: {exc}')
 
sent = 0
with open(CSV_PATH, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Use store_id as partition key for consistent ordering per store
        key = row['store_id'].encode('utf-8')
        future = producer.send(TOPIC, key=key, value=dict(row))
        future.add_callback(on_success).add_errback(on_error)
        sent += 1
        if sent % RATE_PER_SECOND == 0:
            producer.flush()   # batch flush every 500 messages
            time.sleep(1)
            print(f'Published {sent:,} messages...')
 
producer.flush()  # ensure all remaining messages are sent
producer.close()
print(f'Done. Total messages published: {sent:,}')