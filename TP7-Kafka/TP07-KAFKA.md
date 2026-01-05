
##  Installation Apache Kafka sous Windows

تم تثبيت Apache Kafka على نظام Windows بعد التأكد من وجود Java.

```powershell
java -version
```

 في المسار التالي:
تم فك ضغط النسخة الثنائية (binary) في المسار التالي:

`C:\kafka\kafka_2.13-4.1.1`

---
## توليد Cluster ID

تم استخدام نمط **KRaft (sans Zookeeper)**.

في نافذة PowerShell:

`cd C:\kafka\kafka_2.13-4.1.1 
`.\bin\windows\kafka-storage.bat random-uuid`

يتم حفظ الـ **Cluster ID** الناتج لاستخدامه في تهيئة الـ brokers.

---

## اعداد ملف `server.properties` 

على المسار : 
`C:\kafka\kafka_2.13-4.1.1\config\kraft\server.properties

محتواه :

```text
process.roles=broker,controller

node.id=1

controller.quorum.voters=1@localhost:9093


listeners=PLAINTEXT://localhost:9092,CONTROLLER://localhost:9093

listener.security.protocol.map=PLAINTEXT:PLAINTEXT,CONTROLLER:PLAINTEXT

inter.broker.listener.name=PLAINTEXT

controller.listener.names=CONTROLLER


log.dirs=./data/kraft-combined-logs

offsets.topic.replication.factor=1

transaction.state.log.replication.factor=1

transaction.state.log.min.isr=1


auto.create-topics.enable=true

num.partitions=1
```

### نفذنا الـ format للبروكر الأول باستخدام الـ UUID:

```powershell
.\bin\windows\kafka-storage.bat format -t 6a29b5e7-1e53-4792-b588-68866e3e3549 -c .\config\kraft\server.properties
```

### تشغيل البروكر الأول: 

```powershell
.\bin\windows\kafka-server-start.bat .\config\kraft\server.properties
```

---
##  إنشاء Topic

في نافذة PowerShell جديدة:

`cd C:\kafka\kafka_2.13-4.1.1 

`.\bin\windows\kafka-topics.bat --create --topic test --bootstrap-server localhost:9092 --partitions 1 --replication-factor 1`

للتحقق:

`.\bin\windows\kafka-topics.bat --list --bootstrap-server localhost:9092`

---
##  مثال Producer / Consumer

### Producer

في **نافذة PowerShell مستقلة**:

`cd C:\kafka\kafka_2.13-4.1.1 

`.\bin\windows\kafka-console-producer.bat --topic test --bootstrap-server localhost:9092`

كتبنا رسالة مثل:

`Bonjour de Kafka! Message 2 Message 3`


> هذه الرسائل تم إرسالها إلى Kafka Broker.

---

### Consumer

في **نافذة PowerShell مستقلة أخرى**:

`cd C:\kafka\kafka_2.13-4.1.1 

`.\bin\windows\kafka-console-consumer.bat --topic test --from-beginning --bootstrap-server localhost:9092`

عرض لنا الرسائل التي أرسلناها عبر Producer.

`Bonjour de Kafka! Message 2 Message 3`

---
##  إعداد Broker ثاني

تم إعداد عدة brokers، حيث يعمل كل Broker في **نافذة PowerShell مستقلة**.

### Broker الأول

-يعمل كـ **Broker + Controller**

 -تم تشغيله باستخدام ملف `server.properties`

 -يستمع على المنفذ 9092

---

### Broker الثاني

-يعمل كـ **Broker فقط**

-يستخدم ملف `server-2.properties`

-يستمع على المنفذ 9094

-يتصل بالـ Controller الموجود في Broker الأول


في نافذة PowerShell مستقلة أخرى:

`cd C:\kafka\kafka_2.13-4.1.1 

#### محتوى ملف `server-2.properties`

```text
node.id=2

process.roles=broker
  

listeners=PLAINTEXT://localhost:9094

controller.listeners=CONTROLLER://localhost:9093

controller.listener.names=CONTROLLER


log.dirs=C:/kafka/kafka_2.13-4.1.1/data2

metadata.log.dir=C:/kafka/kafka_2.13-4.1.1/meta2


controller.quorum.voters=1@localhost:9093

  
advertised.listeners=PLAINTEXT://localhost:9094
```
### نفذنا الـ format للبروكر الثاني باستخدام نفس الـ UUID:

`.\bin\windows\kafka-storage.bat format -t 6a29b5e7-1e53-4792-b588-68866e3e3549 -c .\config\kraft\server-2.properties 

### تشغيل البروكر الثاني:

`.\bin\windows\kafka-server-start.bat .\config\kraft\server-2.properties`

---
## إنشاء Topic موزع (`multi-test`) 
#### في PowerShell جديد

```powershell
cd C:\kafka\kafka_2.13-4.1.1
.\bin\windows\kafka-topics.bat --create --topic multi-test --bootstrap-server localhost:9092 --partitions 2 --replication-factor 2
.\bin\windows\kafka-topics.bat --describe --topic multi-test --bootstrap-server localhost:9092
```

---
##  مشروع IoT — إعداد مشروع Python وملفات الكود

### إنشاء مجلد المشروع وتثبيت المكتبات

```powershell
cd C:\
mkdir C:\kafka\iot-kafka
cd C:\kafka\iot-kafka

# تثبيت المكتبات — نَصَحنا استخدم confluent-kafka لأنها متوافقة مع Kafka 4.x/KRaft
pip install confluent-kafka
# (لو أردتِ kafka-python بدلاً منه: pip install kafka-python)
```

مشروع الـ IoT في هذا العمل التطبيقي هو **مشروع محاكاة حساسات (Simulated IoT Sensors)**.

يقوم النظام بمحاكاة عدة حساسات تقوم بإرسال بيانات بشكل دوري إلى Kafka، وهذه الحساسات تمثل:

-درجة الحرارة (temperature)

-الرطوبة (humidity)

-الضغط (pressure)

يتم إرسال هذه البيانات بشكل مستمر من Producer إلى Kafka، ثم استهلاكها من Consumer.
###  ملف Producer 

 `C:\kafka\iot-kafka\iot_producer.py`                                          

```python
from confluent_kafka import Producer
import json, time, random

producer = Producer({'bootstrap.servers': 'localhost:9092'})

def delivery_report(err, msg):
    if err:
        print("Delivery failed:", err)
    else:
        print("Message delivered to {} [{}]".format(msg.topic(), msg.partition()))

sensors = ['temperature','humidity','pressure']
try:
    while True:
        data = {
            'sensor_id': random.randint(1,5),
            'sensor_type': random.choice(sensors),
            'value': round(random.uniform(20,100),2),
            'timestamp': time.time()
        }
        producer.produce('multi-test', key=str(data['sensor_id']), value=json.dumps(data), callback=delivery_report)
        producer.poll(0)
        time.sleep(1)
except KeyboardInterrupt:
    producer.flush()
```

###  ملف Consumer

`C:\kafka\iot-kafka\iot_consumer.py`

```python
from confluent_kafka import Consumer
import json

consumer = Consumer({
    'bootstrap.servers': 'localhost:9092,localhost:9094',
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
            print("Consumer error:", msg.error())
            continue
        data = json.loads(msg.value())
        print("Received:", data)
except KeyboardInterrupt:
    pass
finally:
    consumer.close()
```

### تشغيل Producer و Consumer (على نوافذ باورشال منفصلة)

```powershell

cd C:\kafka\iot-kafka
python iot_consumer.py


cd C:\kafka\iot-kafka
python iot_producer.py
```

- شاهدنا رسائل `Message delivered to ...` في Producer و`Received: {...}` في Consumer.