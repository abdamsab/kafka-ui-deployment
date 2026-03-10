import json
import time
from kafka import KafkaProducer

# Configuration
BROKER = '10.36.128.1:9092'
TOPIC = 'test-topic'


producer = KafkaProducer(
    bootstrap_servers=[BROKER],
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
    acks='all',
    retries=3
)

print(f"Producer started. Pushing data to {TOPIC}...")

try:
    counter = 0
    while True:
        payload = {
            'message_id': counter,
            'status': 'active',
            'content': 'Hello from Python!',
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Send data and use .flush() to force it out of the buffer
        producer.send(TOPIC, value=payload)
        producer.flush() 
        
        print(f"Sent: {payload}")
        counter += 1
        time.sleep(2)

except KeyboardInterrupt:
    print("\nShutting down producer...")
finally:
    producer.close()