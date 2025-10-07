# MedCare-AI Microservice

AI-powered telemedicine and diagnostic service for rural and underserved healthcare.

## 🏥 Overview

MedCare-AI provides:
- **AI Symptom Analysis**: Preliminary diagnosis based on patient symptoms
- **Medical Image Analysis**: CNN-based analysis of skin conditions, X-rays
- **Telemedicine**: Video consultations with doctors via WebRTC
- **Electronic Prescriptions**: Digital prescriptions with QR code verification
- **Doctor Matching**: Intelligent matching of patients with available doctors

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- PostgreSQL 14+ with extensions
- Redis (for caching and real-time features)

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Setup database
psql -U postgres -d ia2good -f schema.sql

# Run service
uvicorn main:app --reload --port 8004
```

### Configuration

Create a `.env` file:
```env
DATABASE_URL=postgresql://user:pass@localhost:5432/ia2good
JWT_SECRET=your-secret-key
REDIS_URL=redis://localhost:6379
ML_MODELS_PATH=./ml_models
```

## 📋 API Endpoints

### Symptoms
- `POST /medcare/symptoms/report` - Report symptoms for AI analysis
- `GET /medcare/symptoms/{id}` - Get symptom report
- `GET /medcare/symptoms/patient/{patient_id}` - Get symptom history

### Diagnosis
- `GET /medcare/diagnosis/{symptom_report_id}` - Get AI diagnosis
- `POST /medcare/diagnosis/` - Create manual diagnosis (doctors)

### Consultations
- `POST /medcare/consultations/request` - Request telemedicine consultation
- `GET /medcare/consultations/{id}` - Get consultation details
- `POST /medcare/consultations/{id}/start` - Start video call
- `PUT /medcare/consultations/{id}/complete` - Complete consultation

### Prescriptions
- `POST /medcare/prescriptions/` - Create prescription (doctors only)
- `GET /medcare/prescriptions/{id}` - Get prescription
- `GET /medcare/prescriptions/{id}/pdf` - Download PDF
- `POST /medcare/prescriptions/verify` - Verify QR code (pharmacies)

### Image Analysis
- `POST /medcare/images/analyze` - Analyze medical image with AI
- `GET /medcare/images/{id}` - Get image analysis
- `GET /medcare/images/patient/{patient_id}` - Get image history

## 🧠 AI Models

### Symptom Classifier
- **Type**: Random Forest / Neural Network
- **Purpose**: Classify symptoms into medical conditions
- **Accuracy Target**: >80%

### Skin Condition Model
- **Architecture**: ResNet50 (pretrained, fine-tuned)
- **Classes**: eczema, psoriasis, acne, melanoma, rash, burn
- **Accuracy Target**: >85%
- **Melanoma Sensitivity**: >90% (critical)

### X-ray Analyzer
- **Architecture**: DenseNet / ResNet
- **Purpose**: Detect pneumonia, fractures, TB
- **Dataset**: ChestX-ray14 or similar

## 🔒 Security & Compliance

### HIPAA Compliance
- All medical data encrypted at rest
- Audit logging for all data access
- 7-year data retention policy
- Secure data transmission (TLS 1.3)

### GDPR Compliance
- Patient consent management
- Right to be forgotten
- Data export capability
- Breach notification system

### Authentication
- JWT-based authentication
- Role-based access control (RBAC)
- API key authentication for pharmacies

## 📊 Database Schema

Key tables:
- `medcare_patients` - Patient medical profiles
- `medcare_symptom_reports` - Symptom submissions
- `medcare_diagnoses` - AI and doctor diagnoses
- `medcare_consultations` - Telemedicine sessions
- `medcare_prescriptions` - Electronic prescriptions
- `medcare_medical_images` - Medical images and analysis

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_symptoms.py
```

## 🔧 Development

### Project Structure
```
medcare-ai/
├── main.py                 # FastAPI application
├── config.py              # Configuration
├── api/routes/            # API endpoints
│   ├── symptoms.py
│   ├── diagnosis.py
│   ├── consultations.py
│   ├── prescriptions.py
│   └── image_analysis.py
├── models/                # Pydantic models
│   ├── patient.py
│   ├── consultation.py
│   ├── prescription.py
│   └── medical_record.py
├── services/              # Business logic
│   ├── symptom_analyzer.py
│   ├── diagnosis_engine.py
│   ├── image_analyzer.py
│   └── doctor_matching.py
├── ml_models/            # ML model files
└── tests/                # Test files
```

### Code Style
- Follow PEP 8
- Use type hints
- Document all functions
- Write tests for new features

## 📝 Important Disclaimers

**Medical Disclaimer**: This AI system provides preliminary analysis only. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of qualified healthcare providers with any questions regarding medical conditions.

**Accuracy**: AI models have limitations. False positives and false negatives can occur. All AI diagnoses should be verified by licensed medical professionals.

## 🚀 Deployment

### Docker
```bash
docker build -t medcare-ai .
docker run -p 8004:8004 medcare-ai
```

### Kubernetes
```bash
kubectl apply -f k8s/deployment.yaml
```

## 📞 Support

For issues or questions:
- Open an issue on GitHub
- Contact: support@ia2good.com

## 📄 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions welcome! Please read CONTRIBUTING.md first.

---

**Version**: 1.0.0  
**Last Updated**: January 2025  
**Status**: Development (Phase 1 Complete)
