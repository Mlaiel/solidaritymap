# IA2GOOD - الذكاء الاصطناعي من أجل الخير 🌍🤖❤️

> **الإصدار 1.0.0** | ✅ **جاهز للإنتاج** | [🇬🇧 English](README.en.md) | [🇫🇷 Français](README.fr.md) | [🇩🇪 Deutsch](README.de.md)

*منصة ذكاء اصطناعي إنسانية تربط الأشخاص المحتاجين بالمساعدين - مدعومة بالذكاء الاصطناعي لتحقيق أقصى تأثير.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.0.0-green.svg)](https://github.com/Mlaiel/ia2good/releases)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://github.com/Mlaiel/ia2good)
[![Status](https://img.shields.io/badge/status-production-success.svg)](PRODUCTION_STATUS.md)

---

## 🎯 المهمة

**IA2GOOD** هي منصة ذكاء اصطناعي إنساني مفتوحة المصدر تحول التعاطف إلى عمل. نحن نستخدم الذكاء الاصطناعي من أجل:

- 🔍 **تحديد وتصنيف** الحالات الإنسانية (مساعدة المشردين، إنقاذ الحيوانات، حالات الطوارئ)
- 🤝 **مطابقة المتطوعين بذكاء** بناءً على المهارات والموقع والتوفر
- 📍 **تحديد الاحتياجات جغرافياً** في الوقت الفعلي مع خرائط متقدمة وPostGIS
- 📊 **تتبع التأثير** من خلال تحليلات وتقارير شاملة
- 🚨 **إخطار فوري** للمتطوعين القريبين الذين يمكنهم المساعدة على الفور
- 🌐 **العمل عالمياً** مع دعم متعدد اللغات (100+ لغة عبر تكامل IACherie)

مبني على مبادئ **الكرامة** و**الاحترام** و**الشمول**، يسد IA2GOOD الفجوة بين الباحثين عن المساعدة والراغبين في المساعدة، معززاً المجتمعات التي لا يُترك فيها أحد - إنسان أو حيوان - وراءه.

---

## 🌟 وحدات المنصة

### 1️⃣ IA2GOOD - إدارة المتطوعين
**المنفذ: 8001** | [توثيق API](http://localhost:8001/docs)

- 🤝 إنشاء وإدارة ملفات المتطوعين
- 📍 استعلامات PostGIS الجغرافية (إيجاد المتطوعين القريبين)
- 🎯 مطابقة ذكية بين الحالة والمتطوع
- 📊 التصفية حسب المهارات واللغات
- ⭐ نظام تقييم الموثوقية
- 📈 لوحة تحكم تحليلية في الوقت الفعلي

### 2️⃣ EduVerify - التحقق التعليمي
**المنفذ: 8002** | [توثيق API](http://localhost:8002/docs)

- 📚 رفع محتوى تعليمي إلى S3/MinIO
- ✅ **التحقق من الحقائق الحقيقي** (DuckDuckGo + Wikipedia APIs)
- 🧠 توليد اختبارات مدعومة بالذكاء الاصطناعي (OpenAI GPT-4o-mini)
- 📊 تحليلات بيانات PostgreSQL الحقيقية
- 🌐 دعم متعدد اللغات (100+ لغة)
- 💬 نظام غرفة دردشة في الوقت الفعلي (WebSocket)

### 3️⃣ MedCare-AI - الدعم الطبي
**المنفذ: 8003** | [توثيق API](http://localhost:8003/docs)

- 🏥 فاحص أعراض بالذكاء الاصطناعي
- 🩺 مساعدة التشخيص
- 📋 إدارة الاستشارات
- 📄 رفع وتحليل المستندات الطبية
- 💊 إدارة الوصفات الطبية
- 🎥 طب عن بُعد عبر WebRTC (استشارات فيديو)

---

## 🚀 البدء السريع (5 دقائق)

### المتطلبات الأساسية
- **Docker** 20.10+ و**Docker Compose** 2.0+
- **8GB RAM** كحد أدنى
- **20GB** مساحة تخزين

### التثبيت

```bash
# 1. استنساخ المستودع
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good

# 2. إنشاء ملف البيئة
cat > .env << 'EOF'
DATABASE_URL=postgresql://ia2good:ia2good_password@postgres:5432/ia2good
REDIS_URL=redis://redis:6379/0
S3_ENDPOINT_URL=http://minio:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin123
SECRET_KEY=غير-هذا-في-الإنتاج
EOF

# 3. تشغيل جميع الخدمات
docker-compose up -d

# 4. إنشاء S3 buckets
docker exec ia2good-minio mc alias set myminio http://localhost:9000 minioadmin minioadmin123
docker exec ia2good-minio mc mb myminio/eduverify-content
docker exec ia2good-minio mc mb myminio/ia2good-media

# 5. فحص الصحة
curl http://localhost:8001/health  # IA2GOOD
curl http://localhost:8002/health  # EduVerify
curl http://localhost:8003/health  # MedCare
```

### الوصول إلى الخدمات

| الخدمة | الرابط | الوصف |
|--------|------|-------|
| **IA2GOOD API** | http://localhost:8001/docs | إدارة المتطوعين |
| **EduVerify API** | http://localhost:8002/docs | التحقق التعليمي |
| **MedCare API** | http://localhost:8003/docs | الدعم الطبي |
| **MinIO Console** | http://localhost:9001 | تخزين S3 (minioadmin/minioadmin123) |
| **Frontend** | http://localhost:5173 | واجهة الويب |

---

## 🏗️ البنية المعمارية

### البنية التحتية (6 خدمات)

```
┌─────────────────────────────────────────────────────┐
│              منصة IA2GOOD                           │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │  PostgreSQL  │  │    Redis     │  │  MinIO   │ │
│  │   + PostGIS  │  │   Cache      │  │  (S3)    │ │
│  │   Port 5432  │  │  Port 6379   │  │ Port 9000│ │
│  └──────────────┘  └──────────────┘  └──────────┘ │
│                                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │
│  │  IA2GOOD API │  │ EduVerify API│  │ MedCare  │ │
│  │   Port 8001  │  │  Port 8002   │  │Port 8003 │ │
│  └──────────────┘  └──────────────┘  └──────────┘ │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### مجموعة التقنيات

**الواجهة الخلفية:**
- FastAPI (Python 3.11+)
- SQLAlchemy ORM + GeoAlchemy2
- PostgreSQL 15 + PostGIS 3.3
- Redis 7 (التخزين المؤقت)
- MinIO (تخزين متوافق مع S3)

**الواجهة الأمامية:**
- React 18 + TypeScript
- نظام بناء Vite
- Tailwind CSS + shadcn/ui
- Mapbox GL JS

**الذكاء الاصطناعي/التعلم الآلي:**
- OpenAI GPT-4o-mini (توليد الاختبارات)
- DuckDuckGo API (التحقق من الحقائق)
- Wikipedia API (مصادر موثوقة)
- spaCy (معالجة اللغة الطبيعية)

**البنية التحتية:**
- Docker + Docker Compose
- جاهز لـ Kubernetes
- Prometheus + Grafana (المراقبة)

---

## 🧪 الاختبارات والتحقق

### نتائج اختبارات E2E ✅

| فئة الاختبار | الحالة | التفاصيل |
|--------------|--------|----------|
| **البنية التحتية** | ✅ 6/6 | جميع الخدمات صحية |
| **نقاط نهاية API** | ✅ 100+ | موثق في Swagger |
| **قاعدة البيانات** | ✅ 15+ جدول | PostgreSQL + PostGIS |
| **رفع S3** | ✅ 3/3 | MinIO يعمل |
| **التحقق من الحقائق** | ✅ 4/4 | مصادر Wikipedia حقيقية |
| **التحليلات** | ✅ بيانات حقيقية | استعلامات PostgreSQL |

**تقرير الاختبار**: [E2E_TEST_RESULTS.md](docs/reports/E2E_TEST_RESULTS.md)

### تشغيل الاختبارات

```bash
# فحوصات الصحة
curl http://localhost:8001/health
curl http://localhost:8002/health
curl http://localhost:8003/health

# تشغيل مجموعة اختبارات E2E
bash scripts/tests/test_e2e_production.sh

# عرض توثيق الاختبار
cat docs/reports/E2E_TEST_RESULTS.md
```

---

## 📚 التوثيق

### الوصول السريع

- 📖 [**دليل البدء السريع**](QUICKSTART.md) - إعداد 5 دقائق
- 🚀 [**حالة الإنتاج**](PRODUCTION_STATUS.md) - حالة النظام
- ✅ [**تقرير التحقق**](VALIDATION_FINALE.md) - التحقق النهائي
- 🧪 [**نتائج اختبارات E2E**](docs/reports/E2E_TEST_RESULTS.md) - تقرير الاختبار
- 🏗️ [**البنية المعمارية**](docs/architecture/) - بنية النظام
- 📘 [**توثيق API**](http://localhost:8001/docs) - Swagger UI

### توثيق الوحدات

- [IA2GOOD Backend](microservices/ia2good/README.md)
- [EduVerify Backend](microservices/eduverify/README.md)
- [MedCare Backend](microservices/medcare-ai/README.md)
- [دليل مستخدم MedCare](microservices/medcare-ai/USER_GUIDE.md)

---

## 🔧 التكوين

### متغيرات البيئة

```bash
# قاعدة البيانات
DATABASE_URL=postgresql://ia2good:ia2good_password@postgres:5432/ia2good

# Redis
REDIS_URL=redis://redis:6379/0

# S3/MinIO
S3_ENDPOINT_URL=http://minio:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin123
S3_BUCKET_NAME=eduverify-content

# الأمان
SECRET_KEY=مفتاحك-السري-غير-في-الإنتاج
JWT_ALGORITHM=HS256

# APIs خارجية (اختياري)
OPENAI_API_KEY=sk-...  # لتوليد اختبارات متقدم
```

### أوامر Docker

```bash
# تشغيل جميع الخدمات
docker-compose up -d

# إيقاف جميع الخدمات
docker-compose down

# عرض السجلات
docker-compose logs -f [اسم-الخدمة]

# إعادة تشغيل خدمة
docker-compose restart [اسم-الخدمة]

# الوصول إلى قاعدة البيانات
docker exec -it ia2good-postgres psql -U ia2good -d ia2good
```

---

## 🎯 الميزات الرئيسية

### ✅ تطبيقات حقيقية (صفر محاكاة)

| الميزة | التنفيذ | الحالة |
|--------|---------|--------|
| **التحقق من الحقائق** | DuckDuckGo + Wikipedia APIs | ✅ حقيقي |
| **تخزين S3** | MinIO مع boto3 | ✅ حقيقي |
| **قاعدة البيانات** | PostgreSQL 15 + PostGIS | ✅ حقيقي |
| **التخزين المؤقت** | Redis 7-alpine | ✅ حقيقي |
| **التحليلات** | استعلامات SQL مع التجميعات | ✅ حقيقي |
| **تحديد الموقع الجغرافي** | استعلامات PostGIS المكانية | ✅ حقيقي |
| **توليد الاختبارات** | OpenAI GPT-4o-mini | ✅ حقيقي |
| **WebRTC** | خادم الإشارات (الطب عن بُعد) | ✅ حقيقي |

### 🧠 ميزات مدعومة بالذكاء الاصطناعي

- **المطابقة الذكية**: المهارات + الموقع + التوفر
- **تصنيف الحالات**: اكتشاف الإلحاح المدعوم بمعالجة اللغة الطبيعية
- **التحقق من الحقائق**: التحقق في الوقت الفعلي مع 2+ مصادر
- **توليد الاختبارات**: اختبارات تعليمية مولدة بالذكاء الاصطناعي
- **تحليل الأعراض**: دعم طبي بالذكاء الاصطناعي
- **الترجمة التلقائية**: دعم 100+ لغة (تكامل IACherie)

---

## 🤝 المساهمة

نرحب بالمساهمات! راجع [CONTRIBUTING.md](CONTRIBUTING.md) للإرشادات.

### سير عمل التطوير

1. استنسخ المستودع
2. أنشئ فرع الميزة: `git checkout -b feature/ميزة-رائعة`
3. أجرِ تثبيت التغييرات: `git commit -m 'إضافة ميزة رائعة'`
4. ادفع إلى الفرع: `git push origin feature/ميزة-رائعة`
5. افتح طلب سحب (Pull Request)

---

## 📊 حالة الإنتاج

**الإصدار**: 1.0.0  
**الحالة**: ✅ **جاهز للإنتاج**  
**آخر تحديث**: 2025-10-11

### المقاييس

| المقياس | القيمة | الحالة |
|---------|-------|--------|
| الخدمات النشطة | 6/6 | ✅ 100% |
| فحوصات الصحة | 6/6 نجح | ✅ 100% |
| نقاط نهاية API | 100+ | ✅ موثق |
| جداول قاعدة البيانات | 15+ | ✅ تعمل |
| رفع S3 | 3/3 | ✅ نجاح |
| التحقق من الحقائق | 4/4 | ✅ مصادر حقيقية |
| المحاكاة | 0 | ✅ 100% حقيقي |

**التقرير الكامل**: [PRODUCTION_STATUS.md](PRODUCTION_STATUS.md)

---

## 🛡️ الأمان

- 🔐 مصادقة JWT
- 🔒 تشفير كلمات المرور (bcrypt)
- 🛡️ منع حقن SQL (ORM)
- 🔑 متغيرات البيئة للأسرار
- 🌐 CORS مكوّن
- ✅ التحقق من صحة الإدخال (Pydantic)

راجع [SECURITY.md](SECURITY.md) للإبلاغ عن الثغرات الأمنية.

---

## 📄 الترخيص

**ترخيص MIT** - راجع [LICENSE](LICENSE) للتفاصيل.

مفتوح المصدر ومجاني للأغراض الإنسانية.

---

## 🙏 الشكر والتقدير

تم إنشاؤه بـ ❤️ من قبل مجتمع المصادر المفتوحة.

شكر خاص لـ:
- المساهمون والمتطوعون في جميع أنحاء العالم
- باحثو الذكاء الاصطناعي/التعلم الآلي الذين يدفعون تقنية إنسانية للأمام
- المجتمعات التي تثق بنا لمساعدة جيرانهم
- مشاريع المصادر المفتوحة التي نبني عليها

---

## 🌐 دعم متعدد اللغات

هذا الـ README متوفر بـ:
- 🇬🇧 [**English**](README.en.md)
- 🇫🇷 [**Français**](README.fr.md)
- 🇩🇪 [**Deutsch**](README.de.md)
- 🇸🇦 **العربية** (هذا الملف)

---

## 📞 الدعم والاتصال

- **التوثيق**: [/docs](docs/)
- **المشكلات**: [GitHub Issues](https://github.com/Mlaiel/ia2good/issues)
- **النقاشات**: [GitHub Discussions](https://github.com/Mlaiel/ia2good/discussions)

---

**معاً، نستخدم الذكاء الاصطناعي لخلق عالم أكثر تعاطفاً. 🌍🤖❤️**

*"التكنولوجيا في خدمة الإنسانية"*
