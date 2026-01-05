from confluent_kafka import Producer
import json
import time
import random

producer = Producer({'bootstrap.servers': 'localhost:9092'})

sensors = ['temperature', 'humidity', 'pressure']

def delivery_report(err, msg):
    if err is not None:
        print('Message delivery failed: {}'.format(err))
    else:
        print('Message delivered to {} [{}]'.format(msg.topic(), msg.partition()))

try:
    while True:
        data = {
            'sensor_id': random.randint(1,5),
            'sensor_type': random.choice(sensors),
            'value': round(random.uniform(20.0, 100.0),2),
            'timestamp': time.time()
        } 
        producer.produce('multi-test', key=str(data['sensor_id']), value=json.dumps(data), callback=delivery_report)
        producer.poll(0)  # to trigger delivery report
        time.sleep(2)
except KeyboardInterrupt:
    print("Stopping producer")
    producer.flush()
