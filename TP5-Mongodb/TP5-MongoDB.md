

###  **1. تشغيل خادم MongoDB (mongod)**

#### فتح نافذة PowerShell داخل C:\MongoDB\bin

```powershell
.\mongod.exe --dbpath "C:\data\db"
```

 يقوم هذا الأمر بتشغيل الـ MongoDB Server واستخدام المجلد `C:\data\db` لتخزين البيانات.

---
###  **2. تشغيل واجهة الأوامر Mongo Shell**

#### من نافذة PowerShell ثانية:

```powershell
.\mongo.exe
```

---
###  **3. انشاء قاعدة البيانات info**

```javascript
use info
db
```

 الأمر `db` يسمح بالتأكد أن قاعدة البيانات الحالية هي **info**.

---
###  **4. انشاء Collection وادخال البيانات**

#### **اضافة المنتج Macbook Pro**

```javascript
db.produits.insert({
    nom: "Macbook Pro",
    fabriquant: "Apple",
    prix: 11435.99,
    options: [
        "Intel Core i5",
        "Retina Display",
        "Long life battery"
    ]
})
```

####  **اضافة المنتج Macbook Air**

```javascript
db.produits.insert({
    nom: "Macbook Air",
    fabriquant: "Apple",
    prix: 125794.73,
    ultrabook: true,
    options: [
        "Intel Core i7",
        "SSD",
        "Long life battery"
    ]
})
```

####  **اضافة المنتج Thinkpad X230**

```javascript
db.produits.insert({
    nom: "Thinkpad X230",
    fabriquant: "Lenovo",
    prix: 114358.74,
    ultrabook: true,
    options: [
        "Intel Core i5",
        "SSD",
        "Long life battery"
    ]
})
```

---
###  **5. استعلامات القراءة (Read Queries)**

####  **a) استرجاع كل المنتجات**

```javascript
db.produits.find().pretty()
```

####  **b) استرجاع أول منتج**

```javascript
db.produits.findOne()
```

####  **c) استرجاع الـ _id الخاص بـ Thinkpad**

```javascript
db.produits.find({nom: "Thinkpad X230"})
```

####  **d) العثور على مستند باستخدام الـ _id**


```javascript
db.produits.find({_id: ObjectId("6920e9143e2e1e777eb09a2a")})
```

####  **e) المنتجات ذات السعر أكبر من 13723 DA**

```javascript
db.produits.find({prix: {$gt: 13723}}).pretty()
```

####  **f) أول منتج ultrabook = true**

```javascript
db.produits.findOne({ultrabook: true})
```

####  **g) منتجات اسمها يحتوي "Macbook"**

```javascript
db.produits.findOne({nom: /Macbook/})
```

####  **h) منتجات يبدأ اسمها بـ "Macbook"**

```javascript
db.produits.find({nom: /^Macbook/}).pretty()
```

---
###  **6. حذف المنتجات**

####  **حذف كل منتجات شركة Apple**

```javascript
db.produits.remove({fabriquant: "Apple"})
```

####  **البحث عن منتج من Lenovo**

```javascript
db.produits.find({fabriquant: "Lenovo"})
```

####  **حذفه باستخدام الـ _id**

```javascript
db.produits.remove({_id: ObjectId("6920e9143e2e1e777eb09a2a")})
```

####  **التحقق بعد الحذف**

```javascript
db.produits.find().pretty()
```

---
##  **ملخص العمل :**

   تشغيل خادم MongoDB باستخدام مسار تخزين البيانات.
    
   الدخول الى mongo shell.
    
   انشاء قاعدة بيانات جديدة باسم info.
    
   انشاء collection واضافة المستندات.
    
   تنفيذ استعلامات مختلفة.
    
   حذف مستندات بناءا على المصنع أو ال id.
    
---
