from confluent_kafka import Consumer
import json

consumer = Consumer({
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'iot-group',
    'auto.offset.reset': 'earliest'
})

consumer.subscribe(['multi-test'])

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print("Consumer error: {}".format(msg.error()))
            continue
        try:
            data = json.loads(msg.value())
            print(f"Received: {data}")
        except json.JSONDecodeError:
            print(f"Received non-JSON message: {msg.value()}")
except KeyboardInterrupt:
    print("Stopping consumer")
finally:
    consumer.close()
