import json
import sys
from kafka import KafkaConsumer

# Configuration
BROKER = '10.36.128.1:9092'
TOPIC = 'test-topic'

try:
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=[BROKER],
        auto_offset_reset='earliest', # Start from the beginning if no offset is found
        enable_auto_commit=True,      # Keep track of where we are
        group_id='my-lab-group-v1',   
        value_deserializer=lambda v: json.loads(v.decode('utf-8'))
    )
except Exception as e:
    print(f"Connection error: {e}")
    sys.exit(1)

print(f"Listening on {TOPIC}. Press Ctrl+C to stop.")

try:
    for msg in consumer:
        data = msg.value
        print("-" * 30)
        print(f"New Message!")
        print(f"ID: {data.get('message_id')} | Time: {data.get('timestamp')}")
        print(f"Payload: {data.get('content')}")
        print(f"Source: Partition {msg.partition} @ Offset {msg.offset}")

except KeyboardInterrupt:
    print("\nStopping consumer...")
finally:
    consumer.close()