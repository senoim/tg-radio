# 🗄️ دليل قواعد البيانات المجانية

## نظرة عامة

البوت يدعم SQLite و PostgreSQL. للاستخدام على Railway، يُنصح باستخدام PostgreSQL.

---

## 🆓 الخيارات المجانية

### 1. Neon.tech ⭐ (الأفضل - موصى به)

#### المميزات:
- ✅ **مجاني دائماً**
- ✅ 3 GB تخزين
- ✅ سريع جداً
- ✅ Autoscaling
- ✅ لا يحتاج بطاقة ائتمان

#### الخطوات:

1. **التسجيل:**
   - اذهب إلى: https://neon.tech
   - اضغط "Sign Up"
   - سجل باستخدام GitHub أو Email

2. **إنشاء مشروع:**
   - بعد التسجيل، اضغط "Create a project"
   - **Project name:** `telegram-radio-bot`
   - **Region:** اختر الأقرب (مثلاً: AWS eu-central-1)
   - اضغط "Create project"

3. **الحصول على Connection String:**
   
   بعد الإنشاء مباشرة، ستظهر لك صفحة فيها:
   
   ```
   Connection string:
   postgresql://username:password@ep-xxx.eu-central-1.aws.neon.tech/neondb?sslmode=require
   ```
   
   **انسخ هذا الرابط بالكامل!**

4. **استخدامه في Railway:**
   
   في Railway Variables:
   ```
   DATABASE_URL = postgresql://username:password@ep-xxx...
   ```

#### ملاحظات:
- الباقة المجانية تكفي لـ 1000+ مجموعة
- الأداء ممتاز
- يمكنك عرض البيانات من Dashboard

---

### 2. Supabase 🟢

#### المميزات:
- ✅ 500 MB مجاناً
- ✅ واجهة سهلة
- ✅ Dashboard قوي
- ✅ APIs جاهزة

#### الخطوات:

1. **التسجيل:**
   - https://supabase.com
   - "Start your project"
   - سجل باستخدام GitHub

2. **إنشاء مشروع:**
   - "New Project"
   - **Name:** `radio-bot`
   - **Database Password:** اختر كلمة مرور قوية (احفظها!)
   - **Region:** اختر الأقرب
   - اضغط "Create new project"
   - انتظر 2-3 دقائق

3. **الحصول على Connection String:**
   
   - اذهب إلى: Settings (الترس) → Database
   - ابحث عن "Connection string"
   - اختر "URI"
   - ستجد:
   ```
   postgresql://postgres:[YOUR-PASSWORD]@db.xxx.supabase.co:5432/postgres
   ```
   
   - **مهم:** غيّر `[YOUR-PASSWORD]` بكلمة المرور التي اخترتها!

4. **استخدامه:**
   ```
   DATABASE_URL = postgresql://postgres:كلمة_المرور@db.xxx.supabase.co:5432/postgres
   ```

#### ملاحظات:
- Dashboard قوي لعرض البيانات
- يمكنك إضافة APIs لاحقاً
- الباقة المجانية محدودة قليلاً

---

### 3. ElephantSQL 🐘

#### المميزات:
- ✅ 20 MB مجاناً (صغير لكن يكفي)
- ✅ بسيط جداً
- ✅ سريع الإعداد

#### الخطوات:

1. **التسجيل:**
   - https://www.elephantsql.com
   - "Get a managed database today"
   - سجل بـ Email

2. **إنشاء Instance:**
   - "Create New Instance"
   - **Name:** `radio-bot`
   - **Plan:** Tiny Turtle (Free)
   - **Region:** اختر الأقرب
   - "Review" → "Create instance"

3. **الحصول على URL:**
   - اضغط على instance الذي أنشأته
   - انسخ "URL":
   ```
   postgres://username:password@xxx.db.elephantsql.com/username
   ```

4. **استخدامه:**
   ```
   DATABASE_URL = postgres://username:password@...
   ```
   
   **ملاحظة:** البوت سيحول `postgres://` إلى `postgresql://` تلقائياً

#### تحذير:
- 20 MB فقط = حوالي 500-1000 أغنية
- مناسب للاستخدام الخفيف فقط

---

### 4. Railway PostgreSQL 🚂 (مدمج)

#### المميزات:
- ✅ سهل (كله في مكان واحد)
- ✅ سريع الربط
- ⚠️ يستهلك من رصيد Railway

#### الخطوات:

1. **في مشروع Railway:**
   - اضغط "New"
   - "Database"
   - "Add PostgreSQL"

2. **الربط التلقائي:**
   - Railway سيضيف `DATABASE_URL` تلقائياً
   - لن تحتاج لفعل شيء!

3. **عرض Connection String:**
   - اضغط على PostgreSQL service
   - Variables
   - انسخ قيمة `DATABASE_URL`

#### ملاحظات:
- سهل جداً
- لكن يستهلك من الـ $5 الشهرية
- إذا نفذ الرصيد، ستتوقف قاعدة البيانات!

---

## 📊 المقارنة

| الخدمة | التخزين المجاني | السرعة | سهولة الإعداد | التوصية |
|--------|-----------------|---------|---------------|----------|
| **Neon** | 3 GB | ⚡⚡⚡ | ⭐⭐⭐ | ✅ الأفضل |
| **Supabase** | 500 MB | ⚡⚡ | ⭐⭐⭐ | ✅ ممتاز |
| **ElephantSQL** | 20 MB | ⚡⚡ | ⭐⭐⭐⭐ | ⚠️ للتجربة فقط |
| **Railway DB** | حسب الرصيد | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | ⚠️ يستهلك الرصيد |

---

## 💡 التوصيات

### للاستخدام الخفيف (1-5 مجموعات):
✅ **ElephantSQL** أو **Railway DB**

### للاستخدام المتوسط (5-50 مجموعة):
✅ **Supabase**

### للاستخدام المكثف (50+ مجموعة):
✅ **Neon.tech** - الخيار الأفضل!

---

## 🔄 التبديل بين القواعد

إذا أردت تغيير قاعدة البيانات:

1. **في Railway Variables:**
   - غيّر قيمة `DATABASE_URL`
   - احفظ

2. **أعد تشغيل البوت:**
   - Settings → Restart

3. **ملاحظة:**
   - البيانات القديمة لن تنتقل تلقائياً
   - ستبدأ بقاعدة فارغة

---

## 🛡️ نصائح الأمان

### لا تشارك Connection String!
- هذا الرابط يعطي وصول كامل للقاعدة
- احفظه في مكان آمن

### استخدم كلمات مرور قوية:
```
❌ ضعيف: 123456
✅ قوي: Kx9#mZ$pL2@vN5qR
```

### نسخ احتياطي دوري:
- Neon و Supabase يوفرون backups تلقائية
- لكن من الأفضل عمل نسخة يدوية

---

## 📱 أمثلة Connection Strings

### Neon:
```
postgresql://user:pass@ep-cool-darkness-123456.eu-central-1.aws.neon.tech/neondb?sslmode=require
```

### Supabase:
```
postgresql://postgres:yourpassword@db.abcdefghij.supabase.co:5432/postgres
```

### ElephantSQL:
```
postgres://user:pass@jelani.db.elephantsql.com/username
```

### Railway:
```
postgresql://postgres:pass@containers-us-west-123.railway.app:7654/railway
```

---

## ❓ FAQ

### س: هل يمكن استخدام MySQL؟
ج: البوت مصمم لـ PostgreSQL و SQLite. MySQL غير مدعوم حالياً.

### س: ماذا لو نفذت المساحة؟
ج: 
- **Neon:** 3 GB تكفي لآلاف الأغاني
- **Supabase:** يمكنك الترقية أو حذف الأغاني القديمة
- **ElephantSQL:** احذف الأغاني القديمة أو انتقل لخدمة أخرى

### س: هل البيانات آمنة؟
ج: نعم، جميع هذه الخدمات موثوقة وتستخدم تشفير SSL.

### س: كيف أحذف قاعدة البيانات؟
ج: من Dashboard الخاص بالخدمة، يمكنك حذف المشروع بالكامل.

---

## 🎯 الخلاصة

**للبدء السريع:** استخدم **Neon.tech**

**الخطوات:**
1. سجل على Neon.tech
2. أنشئ مشروع
3. انسخ Connection String
4. ضعه في Railway Variables كـ `DATABASE_URL`
5. شغّل البوت!

**هذا كل شيء! قاعدة بياناتك جاهزة! 🎉**

---

**آخر تحديث:** فبراير 2026  
**الإصدار:** 1.0.0
