# 🚂 دليل تنصيب البوت على Railway.com

## 📋 جدول المحتويات
1. [المتطلبات](#المتطلبات)
2. [إعداد قاعدة البيانات الخارجية](#إعداد-قاعدة-البيانات)
3. [رفع المشروع على GitHub](#رفع-المشروع-على-github)
4. [التنصيب على Railway](#التنصيب-على-railway)
5. [الإعدادات](#الإعدادات)
6. [التشغيل والمراقبة](#التشغيل-والمراقبة)

---

## ✅ المتطلبات

### 1. حساب GitHub
- إذا لم يكن لديك، أنشئ حساب على [GitHub.com](https://github.com)

### 2. حساب Railway
- سجل على [Railway.com](https://railway.com)
- يمكنك التسجيل باستخدام GitHub

### 3. معلومات تليجرام
- API ID و API Hash من [my.telegram.org](https://my.telegram.org)
- Bot Token من [@BotFather](https://t.me/BotFather)
- Session String (سننشئه لاحقاً)

### 4. قاعدة بيانات PostgreSQL خارجية (اختياري)
خيارات مجانية:
- [Neon.tech](https://neon.tech) - موصى به
- [Supabase](https://supabase.com)
- [ElephantSQL](https://www.elephantsql.com)
- استخدام قاعدة Railway نفسها

---

## 🗄️ إعداد قاعدة البيانات الخارجية

### الخيار 1: Neon.tech (موصى به - مجاني)

#### الخطوات:

1. **التسجيل:**
   - اذهب إلى [neon.tech](https://neon.tech)
   - سجل حساب جديد (يمكنك استخدام GitHub)

2. **إنشاء مشروع:**
   - اضغط "Create a project"
   - اختر المنطقة الأقرب لك
   - اختر اسم للمشروع: `telegram_radio_bot`

3. **الحصول على رابط الاتصال:**
   - بعد الإنشاء، ستجد "Connection String"
   - انسخه، سيكون مثل:
   ```
   postgresql://username:password@ep-xxx.region.aws.neon.tech/dbname?sslmode=require
   ```

4. **احفظ الرابط!** ستحتاجه في Railway

---

### الخيار 2: Supabase (مجاني أيضاً)

1. **التسجيل:**
   - اذهب إلى [supabase.com](https://supabase.com)
   - أنشئ حساب

2. **إنشاء مشروع:**
   - "New Project"
   - اختر اسم وكلمة مرور قوية
   - المنطقة: اختر الأقرب

3. **الحصول على رابط الاتصال:**
   - اذهب لـ "Project Settings" → "Database"
   - انسخ "Connection string" (URI)
   - غيّر `[YOUR-PASSWORD]` بكلمة المرور

---

### الخيار 3: استخدام قاعدة Railway نفسها

سنضيف قاعدة بيانات PostgreSQL مباشرة في Railway (خطوات لاحقاً).

---

## 📤 رفع المشروع على GitHub

### الطريقة 1: عبر GitHub Web (الأسهل)

1. **إنشاء Repository جديد:**
   - اذهب إلى [github.com/new](https://github.com/new)
   - الاسم: `telegram-radio-bot`
   - اجعله Private (خاص)
   - لا تضف README
   - اضغط "Create repository"

2. **رفع الملفات:**
   - اضغط "uploading an existing file"
   - اسحب وأفلت جميع ملفات البوت
   - أو اضغط "choose your files" واختر الملفات
   - **مهم:** تأكد من رفع هذه الملفات:
     ```
     bot.py
     config.py
     database.py
     radio_manager.py
     generate_session.py
     requirements.txt
     Dockerfile
     railway.json
     .dockerignore
     ```
   - اضغط "Commit changes"

---

### الطريقة 2: عبر Git Command Line

إذا كنت تستخدم Git:

```bash
# في مجلد البوت
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/telegram-radio-bot.git
git push -u origin main
```

---

## 🚂 التنصيب على Railway

### الخطوة 1: إنشاء مشروع جديد

1. **تسجيل الدخول:**
   - اذهب إلى [railway.app](https://railway.app)
   - سجل دخول

2. **مشروع جديد:**
   - اضغط "New Project"
   - اختر "Deploy from GitHub repo"
   - إذا لم تربط GitHub بعد:
     - اضغط "Configure GitHub App"
     - اختر Repository الذي أنشأته
     - وافق على الصلاحيات

3. **اختيار Repository:**
   - اختر `telegram-radio-bot`
   - Railway سيبدأ بناء المشروع تلقائياً

---

### الخطوة 2: إضافة قاعدة البيانات (إذا استخدمت Railway Database)

1. **في نفس المشروع:**
   - اضغط "New"
   - اختر "Database"
   - اختر "PostgreSQL"

2. **ربط قاعدة البيانات:**
   - Railway سيعطيك متغير `DATABASE_URL` تلقائياً
   - لن تحتاج لإضافته يدوياً

---

### الخطوة 3: إضافة المتغيرات البيئية (Environment Variables)

**مهم جداً!** البوت يحتاج هذه المعلومات:

1. **في صفحة المشروع:**
   - اضغط على البوت (service)
   - اذهب لـ "Variables"

2. **أضف المتغيرات التالية:**

   اضغط "New Variable" لكل واحد:

   ```
   API_ID
   قيمة: 12345678 (ضع API ID الخاص بك)
   
   API_HASH
   قيمة: abc123def456 (ضع API Hash الخاص بك)
   
   BOT_TOKEN
   قيمة: 123456:ABC-DEF... (ضع Bot Token)
   
   SESSION_STRING
   قيمة: [سننشئه في الخطوة التالية]
   
   DATABASE_URL (فقط إذا استخدمت قاعدة خارجية)
   قيمة: postgresql://username:password@...
   
   SUDO_USERS (اختياري)
   قيمة: 123456789 (ضع معرف تليجرام الخاص بك)
   ```

---

## 🔑 إنشاء Session String

**مهم:** لا يمكن إنشاء Session String مباشرة على Railway، يجب إنشاؤه على جهازك المحلي.

### على جهازك (Windows/Linux/Mac):

1. **تثبيت المتطلبات:**
   ```bash
   pip install pyrogram TgCrypto
   ```

2. **تشغيل سكريبت التوليد:**
   ```bash
   python generate_session.py
   ```

3. **إدخال المعلومات:**
   - API ID
   - API Hash
   - رقم الهاتف (+964...)
   - رمز التحقق من تليجرام
   - كلمة المرور (إذا كان لديك)

4. **انسخ Session String:**
   ```
   SESSION_STRING = "1BVtsOIcBu7...طويل جداً...xyz"
   ```

5. **أضفه في Railway:**
   - ارجع لـ Railway
   - Variables → New Variable
   - الاسم: `SESSION_STRING`
   - القيمة: [الصق النص الطويل]
   - Save

---

## ▶️ التشغيل

### البوت سيشتغل تلقائياً!

بعد إضافة جميع المتغيرات:

1. Railway سيعيد بناء البوت
2. سيبدأ التشغيل تلقائياً
3. تابع الـ Logs للتأكد

---

## 📊 المراقبة والصيانة

### عرض السجلات (Logs):

1. في صفحة المشروع
2. اضغط على service البوت
3. اذهب لـ "Deployments"
4. اضغط على آخر deployment
5. شاهد Logs

### السجلات الصحية:
```
🚀 جاري بدء تشغيل البوت...
✅ الحساب المساعد جاهز
✅ البوت جاهز
✅ نظام التشغيل التلقائي جاهز
🎵 الراديو يعمل الآن!
```

### إعادة التشغيل:

1. في صفحة البوت
2. Settings → اضغط "Restart"

---

## 🔧 إعدادات إضافية

### تغيير المنطقة (Region):

1. Settings → Region
2. اختر الأقرب جغرافياً لك

### إيقاف البوت مؤقتاً:

1. Settings
2. Service → Pause

### تفعيله مرة أخرى:

1. Service → Resume

---

## 💰 التكاليف

### Railway - الباقة المجانية:

- **$5 رصيد شهري مجاني**
- **500 ساعة تشغيل**
- **كافي للبوت إذا:**
  - استخدام خفيف
  - قاعدة بيانات خارجية (Neon)
  - عدد قليل من المجموعات

### إذا نفذ الرصيد:

خيارات:
1. استخدم قاعدة Neon (مجانية دائماً)
2. قلل استخدام Railway
3. انتقل لـ VPS رخيص

---

## ❓ حل المشاكل

### المشكلة: البوت لا يعمل

**الحل:**
1. تحقق من Logs
2. تأكد من جميع المتغيرات موجودة
3. تأكد من Session String صحيح

### المشكلة: Database error

**الحل:**
1. تحقق من `DATABASE_URL`
2. تأكد من الرابط صحيح
3. جرب قاعدة Railway بدلاً من الخارجية

### المشكلة: Out of memory

**الحل:**
1. قلل `MAX_FILE_SIZE` في Variables
2. امسح الأغاني القديمة
3. استخدم VPS بدلاً من Railway

### المشكلة: البوت يتوقف فجأة

**الحل:**
1. تحقق من الـ Logs
2. قد يكون Session String انتهى
3. أعد إنشاء Session String

---

## 🎯 نصائح للاستخدام الأمثل

### 1. استخدم قاعدة بيانات خارجية
- Neon.tech مجاني دائماً
- يوفر رصيد Railway

### 2. قلل حجم الملفات
```
في Railway Variables:
MAX_FILE_SIZE = 100 (بدلاً من 200)
```

### 3. استخدم CDN للأغاني
- حمّل الأغاني على Google Drive
- أضف الروابط بدلاً من الملفات

### 4. نظف قاعدة البيانات دورياً
```python
# احذف الأغاني القديمة
# يمكنك إضافة سكريبت للتنظيف
```

---

## 📋 Checklist - قائمة التحقق

قبل التشغيل، تأكد من:

- [x] حساب GitHub موجود
- [x] Repository تم إنشاؤه
- [x] ملفات البوت مرفوعة
- [x] حساب Railway موجود
- [x] قاعدة بيانات جاهزة (Railway أو خارجية)
- [x] API ID و API Hash موجودين
- [x] Bot Token موجود
- [x] Session String تم إنشاؤه
- [x] جميع المتغيرات في Railway
- [x] البوت يعمل بدون أخطاء
- [x] السجلات تظهر ✅

---

## 🎉 النجاح!

إذا رأيت في Logs:
```
✅ الحساب المساعد جاهز
✅ البوت جاهز
🎵 الراديو يعمل الآن!
```

**مبروك! البوت يعمل على Railway! 🚂🎵**

---

## 📞 روابط مهمة

- Railway: https://railway.app
- Neon Database: https://neon.tech
- GitHub: https://github.com
- Telegram API: https://my.telegram.org
- BotFather: https://t.me/BotFather

---

## 🔄 التحديثات المستقبلية

لتحديث البوت:

1. عدّل الملفات في GitHub
2. اضغط Commit
3. Railway سيعيد البناء تلقائياً

أو:

1. في Railway → Deployments
2. اضغط "Redeploy"

---

**تاريخ الإنشاء:** فبراير 2026  
**الإصدار:** 1.0.0 - Railway Edition  
**الحالة:** ✅ جاهز للنشر

**استمتع براديوك على السحابة! ☁️🎵**
