# 🚀 IA2GOOD - QUICK START GUIDE

**Version**: 1.0.0  
**Status**: ✅ PRODUCTION READY  
**Platform**: Docker Compose  

---

## 📦 Prerequisites

- Docker 20.10+
- Docker Compose 2.0+
- 8GB RAM minimum
- 20GB disk space

---

## ⚡ Quick Start (5 minutes)

### 1. Clone Repository
```bash
git clone https://github.com/Mlaiel/ia2good.git
cd ia2good
```

### 2. Create Environment File
```bash
cat > .env << 'EOF'
# Database
DATABASE_URL=postgresql://ia2good:ia2good_password@postgres:5432/ia2good

# Redis
REDIS_URL=redis://redis:6379/0

# S3/MinIO
S3_ENDPOINT_URL=http://minio:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin123
S3_BUCKET_NAME=eduverify-content

# Security (CHANGE IN PRODUCTION!)
SECRET_KEY=your-secret-key-change-in-production
JWT_ALGORITHM=HS256

# Optional: OpenAI for advanced features
# OPENAI_API_KEY=sk-your-key-here
EOF
```

### 3. Start All Services
```bash
docker-compose up -d
```

Wait ~30 seconds for all services to be healthy.

### 4. Create MinIO Buckets
```bash
docker exec ia2good-minio mc alias set myminio http://localhost:9000 minioadmin minioadmin123
docker exec ia2good-minio mc mb myminio/eduverify-content
docker exec ia2good-minio mc mb myminio/ia2good-media
```

### 5. Verify Health
```bash
curl http://localhost:8001/health  # IA2GOOD
curl http://localhost:8002/health  # EduVerify
curl http://localhost:8003/health  # MedCare
```

Expected response: `{"status":"healthy",...}`

---

## 🎉 You're Ready!

### Access Services

| Service | URL | Description |
|---------|-----|-------------|
| **IA2GOOD API** | http://localhost:8001/docs | Volunteer management |
| **EduVerify API** | http://localhost:8002/docs | Educational verification |
| **MedCare API** | http://localhost:8003/docs | Medical assistance |
| **MinIO Console** | http://localhost:9001 | S3 storage (minioadmin/minioadmin123) |

### Try Your First Request

**Upload Educational Content**:
```bash
echo "Test educational content" > test.txt

curl -X POST http://localhost:8002/eduverify/content/upload \
  -F "file=@test.txt" \
  -F "title=Test Content" \
  -F "subject=mathematics" \
  -F "content_type=text" \
  -F "language=en"
```

**Fact-Check a Claim**:
```bash
curl -X POST http://localhost:8002/eduverify/fact-check \
  -H "Content-Type: application/json" \
  -d '{
    "claim": "Paris is the capital of France",
    "language": "en"
  }'
```

**Search Nearby Volunteers** (Paris coordinates):
```bash
curl "http://localhost:8001/volunteers/nearby?latitude=48.8566&longitude=2.3522&radius_km=10"
```

---

## 📚 Next Steps

1. **Explore APIs**: Visit Swagger docs at `/docs` endpoints
2. **Read Documentation**: Check `/docs/reports/E2E_TEST_RESULTS.md`
3. **Production Status**: See `/PRODUCTION_STATUS.md`
4. **Integrate IACherie**: Add 644 languages/dialects support

---

## 🛠️ Useful Commands

### View Logs
```bash
docker-compose logs -f ia2good-api
docker-compose logs -f eduverify-api
docker-compose logs -f medcare-api
```

### Stop All Services
```bash
docker-compose down
```

### Restart Single Service
```bash
docker-compose restart eduverify-api
```

### Access Database
```bash
docker exec -it ia2good-postgres psql -U ia2good -d ia2good
```

### Check Database Tables
```bash
docker exec ia2good-postgres psql -U ia2good -d ia2good -c "\dt"
```

---

## 🐛 Troubleshooting

### Service Not Healthy?
```bash
docker-compose ps
docker-compose logs [service-name]
```

### Database Connection Error?
```bash
docker exec ia2good-postgres pg_isready -U ia2good
```

### MinIO Bucket Error?
```bash
docker exec ia2good-minio mc ls myminio/
```

### Clear Everything (Fresh Start)
```bash
docker-compose down -v  # WARNING: Deletes all data!
docker-compose up -d
```

---

## 📊 Verify Installation

Run comprehensive tests:
```bash
bash scripts/tests/test_e2e_production.sh
```

Check production status:
```bash
cat PRODUCTION_STATUS.md
```

---

## 🎯 What's Working?

✅ **IA2GOOD Module**
- Volunteer management (create, list, update profiles)
- PostGIS geospatial queries (nearby volunteers)
- Case/need management
- Skills & language matching
- Analytics dashboard

✅ **EduVerify Module**
- Content upload to MinIO/S3
- Real fact-checking (DuckDuckGo + Wikipedia APIs)
- Quiz generation with OpenAI (optional)
- Analytics with real PostgreSQL data
- Multi-language support (100+ languages)

✅ **MedCare Module**
- Symptom checker
- Consultation management
- Medical document upload
- Prescription management
- WebRTC telemedicine (signaling ready)

✅ **Infrastructure**
- PostgreSQL 15 + PostGIS 3.3
- Redis 7 (3 databases)
- MinIO S3-compatible storage
- Docker Compose orchestration
- Persistent volumes

---

## 🚀 Production Deployment

For production deployment with Kubernetes, see:
- `/infrastructure/k8s/` - Kubernetes manifests
- `/docs/guides/DEPLOYMENT.md` - Deployment guide

For AWS/GCP/Azure deployment:
- Use provided Docker images
- Configure environment variables
- Setup RDS/CloudSQL for database
- Use S3/Cloud Storage instead of MinIO

---

## 📞 Support

- **Documentation**: `/docs/`
- **Issues**: https://github.com/Mlaiel/ia2good/issues
- **Test Results**: `/docs/reports/E2E_TEST_RESULTS.md`
- **Production Status**: `/PRODUCTION_STATUS.md`

---

## ✅ Success!

If all health checks pass, you now have a **fully functional humanitarian AI platform** running locally!

🎉 **Welcome to IA2GOOD!**

Next: Integrate IACherie for 644 languages/dialects support and start making an impact!
