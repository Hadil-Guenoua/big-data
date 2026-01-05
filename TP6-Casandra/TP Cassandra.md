
##  **Rapport – TP Cassandra (Restaurants & Inspections Database)**

---
## 1. اعداد بيئة العمل

###  تشغيل حاوية Cassandra عبر Docker

استخدمنا Docker لتشغيل نسخة جاهزة من Cassandra. بعد تشغيل الحاوية يمكن الدخول إليها باستخدام:

```powershell
docker exec -it mon-cassandra cqlsh
```

هذه الخطوة تفتح لنا واجهة CQLSH للتعامل مع قاعدة البيانات.

---
## 2. إنشاء قاعدة البيانات

قمنا بإنشاء Keyspace باسم **resto_NY** :

```sql
CREATE KEYSPACE IF NOT EXISTS resto_NY
WITH REPLICATION = {
    'class' : 'SimpleStrategy',
    'replication_factor': 1
};
```

ثم للعمل داخل هذا الـ Keyspace:

```sql
USE resto_NY;
```

---
## 3. إنشاء الجداول 

قمنا بإنشاء جدولين:

###  جدول Restaurant


```sql
CREATE TABLE Restaurant (
    id INT,
    Name VARCHAR,
    borough VARCHAR,
    BuildingNum VARCHAR,
    Street VARCHAR,
    ZipCode INT,
    Phone TEXT,
    CuisineType VARCHAR,
    PRIMARY KEY (id)
);
```

إنشاء فهرس على CuisineType:

```sql
CREATE INDEX fk_Restaurant_cuisine ON Restaurant (CuisineType);
```

###  جدول Inspection


```sql
CREATE TABLE Inspection (
    idRestaurant INT,
    InspectionDate date,
    ViolationCode VARCHAR,
    ViolationDescription VARCHAR,
    CriticalFlag VARCHAR,
    Score INT,
    Grade VARCHAR,
    PRIMARY KEY (idRestaurant, InspectionDate)
);
```

إنشاء فهرس على Grade:

```sql
CREATE INDEX fk_Inspection_Restaurant ON Inspection (Grade);
```

للتحقق مما إذا تم إنشاء الجداول بشكل صحيح :

```sql
DESC Restaurant;
DESC Inspection;
```
---
## 4. استيراد البيانات (CSV Import)

###  نقل ملفات CSV إلى الحاوية

بعد فك الضغط عن ملفات:

-restaurants.csv

-restaurants_inspections.csv


تم نسخها إلى داخل حاوية Cassandra:

```bash
docker cp "C:\...\restaurants.csv" mon-cassandra:/
docker cp "C:\...\restaurants_inspections.csv" mon-cassandra:/
```

للتحقق من وجود الملفات:

```bash
docker exec -it mon-cassandra ls /
```

---

### استيراد البيانات داخل Cassandra

استخدمنا أوامر COPY لتحميل البيانات:

#### Restaurant

```sql
COPY Restaurant (id, name, borough, buildingnum, street, zipcode, phone, cuisinetype)
FROM '/restaurants.csv'
WITH DELIMITER=',';
```

#### Inspection

```sql
COPY Inspection (idRestaurant, inspectiondate, violationcode, violationdescription, criticalflag, score, grade)
FROM '/restaurants_inspections.csv'
WITH DELIMITER=',';
```

للتحقق من عدد الصفوف:

```sql
SELECT count(*) FROM Restaurant;
SELECT count(*) FROM Inspection;
```

---
## 5. تنفيذ الاستعلامات (CQL Queries)

###  **عرض جميع المطاعم**

```sql
SELECT * FROM Restaurant;
```


---
###  **عرض الأسماء فقط  لجميع المطاعم**

```sql
SELECT name FROM Restaurant;
```

---
###  **اسم وحي المطعم صاحب المعرف 41569764**

```sql
SELECT name, borough
FROM Restaurant
WHERE id = 41569764;
```

---
###  **تواريخ ودرجات Inspection لهذا المطعم**

```sql
SELECT inspectiondate, grade
FROM Inspection
WHERE idRestaurant = 41569764;
```

---
###  **عرض أسماء المطاعم التي تقدم الطعام الفرنسي**

```sql
SELECT name 
FROM Restaurant
WHERE CuisineType = 'French';
```

---
###  **أسماء المطاعم الموجودة في BROOKLYN**


```sql
SELECT name FROM Restaurant
WHERE borough = 'BROOKLYN'
ALLOW FILTERING;
```

---
###  **درجات وسكور التفتيش للمطعم 41569764 بشرط score ≥ 10**

```sql
SELECT grade, score
FROM Inspection
WHERE idRestaurant = 41569764
AND score >= 10
ALLOW FILTERING;
```

---
###  **الدرجات غير الفارغة لجميع التفتيشات التي لها score > 30**


```sql
SELECT grade
FROM Inspection
WHERE score > 30
AND grade > ''
ALLOW FILTERING;
```

---
###  **عدد الصفوف للاستعلام السابق**

```sql
SELECT COUNT(*)
FROM Inspection
WHERE score > 30
AND grade > ''
ALLOW FILTERING;
```


