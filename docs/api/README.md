# IA2GOOD Platform - API Documentation

## 📋 Overview

The IA2GOOD platform exposes RESTful APIs for four main modules:
- **IA2GOOD**: Humanitarian case management and volunteer matching
- **Guardian**: Security patrol and incident management
- **EduVerify**: Educational document verification
- **MedCare**: Telemedicine and AI-powered health consultations

All APIs follow REST principles and return JSON responses.

## 🌐 Base URLs

### Production
```
https://api.ia2good.com/ia2good      # IA2GOOD API
https://api.ia2good.com/guardian     # Guardian API
https://api.ia2good.com/eduverify    # EduVerify API
https://api.ia2good.com/medcare      # MedCare API
```

### Staging
```
https://staging-api.ia2good.com/ia2good
https://staging-api.ia2good.com/guardian
https://staging-api.ia2good.com/eduverify
https://staging-api.ia2good.com/medcare
```

### Local Development
```
http://localhost:8001    # IA2GOOD
http://localhost:8002    # Guardian
http://localhost:8003    # EduVerify
http://localhost:8004    # MedCare
```

## 🔐 Authentication

All protected endpoints require a JWT token in the Authorization header.

### Register

```http
POST /auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securePassword123",
  "full_name": "John Doe",
  "phone": "+33612345678"
}
```

**Response:**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "full_name": "John Doe",
  "created_at": "2025-01-08T10:30:00Z"
}
```

### Login

```http
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 1800
}
```

### Using Authentication

```http
GET /profile
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

## 📡 Common Response Format

### Success Response

```json
{
  "success": true,
  "data": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Example Item"
  },
  "message": "Operation completed successfully"
}
```

### Error Response

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data",
    "details": {
      "email": ["Email is required"],
      "password": ["Password must be at least 8 characters"]
    }
  }
}
```

## 🏥 IA2GOOD API

### Cases

#### List Cases

```http
GET /ia2good/cases
Authorization: Bearer <token>
```

**Query Parameters:**
- `page` (int): Page number (default: 1)
- `per_page` (int): Items per page (default: 20, max: 100)
- `type` (string): Case type filter (homeless, animal, emergency, other)
- `status` (string): Status filter (open, claimed, in_progress, completed)
- `lat` (float): Latitude for location-based search
- `lng` (float): Longitude for location-based search
- `radius` (int): Search radius in km (default: 10)

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "550e8400-e29b-41d4-a716-446655440000",
        "type": "homeless",
        "title": "Help needed for homeless person",
        "description": "Need assistance providing food and shelter",
        "status": "open",
        "urgency_level": 7,
        "location": {
          "lat": 48.8566,
          "lng": 2.3522,
          "address": "Paris, France"
        },
        "photos": ["https://s3.amazonaws.com/..."],
        "created_at": "2025-01-08T10:00:00Z"
      }
    ],
    "pagination": {
      "page": 1,
      "per_page": 20,
      "total": 150,
      "pages": 8
    }
  }
}
```

#### Create Case

```http
POST /ia2good/cases
Authorization: Bearer <token>
Content-Type: application/json

{
  "type": "homeless",
  "title": "Help needed for homeless person",
  "description": "Elderly person needs shelter and food",
  "location": {
    "lat": 48.8566,
    "lng": 2.3522,
    "address": "123 Rue de Paris, 75001 Paris"
  },
  "urgency_level": 8,
  "volunteers_needed": 2
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "status": "open",
    "ai_classification": {
      "confidence": 0.95,
      "tags": ["urgent", "food", "shelter"]
    }
  }
}
```

#### Claim Case

```http
POST /ia2good/cases/{case_id}/claim
Authorization: Bearer <token>
```

#### Upload Case Photo

```http
POST /ia2good/cases/{case_id}/photos
Authorization: Bearer <token>
Content-Type: multipart/form-data

file: (binary)
```

## 🛡️ Guardian API

### Patrols

#### Start Patrol

```http
POST /guardian/patrols
Authorization: Bearer <token>
Content-Type: application/json

{
  "zone": "zone_a",
  "start_location": {
    "lat": 48.8566,
    "lng": 2.3522
  }
}
```

#### Update Location

```http
PUT /guardian/patrols/{patrol_id}/location
Authorization: Bearer <token>
Content-Type: application/json

{
  "lat": 48.8570,
  "lng": 2.3525,
  "timestamp": "2025-01-08T10:30:00Z"
}
```

#### Report Incident

```http
POST /guardian/incidents
Authorization: Bearer <token>
Content-Type: application/json

{
  "type": "suspicious_activity",
  "severity": "medium",
  "description": "Suspicious person loitering",
  "location": {
    "lat": 48.8566,
    "lng": 2.3522
  },
  "patrol_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

## 🎓 EduVerify API

### Document Verification

#### Upload Document

```http
POST /eduverify/documents
Authorization: Bearer <token>
Content-Type: multipart/form-data

file: (binary)
document_type: "diploma"
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "status": "processing",
    "document_type": "diploma",
    "ai_analysis": {
      "authenticity_score": 0.92,
      "detected_fields": {
        "institution": "University of Paris",
        "degree": "Bachelor of Science",
        "date": "2024-06-15"
      }
    }
  }
}
```

#### Check Verification Status

```http
GET /eduverify/documents/{document_id}
Authorization: Bearer <token>
```

## 🏥 MedCare API

### Consultations

#### Request Consultation

```http
POST /medcare/consultations
Authorization: Bearer <token>
Content-Type: application/json

{
  "type": "video",
  "symptoms": ["fever", "cough", "headache"],
  "urgency": "normal",
  "preferred_time": "2025-01-09T14:00:00Z"
}
```

#### AI Symptom Analysis

```http
POST /medcare/ai/analyze-symptoms
Authorization: Bearer <token>
Content-Type: application/json

{
  "symptoms": ["fever", "cough", "sore throat"],
  "duration_days": 3,
  "severity": "moderate",
  "age": 35,
  "gender": "male"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "possible_conditions": [
      {
        "name": "Common Cold",
        "probability": 0.65,
        "severity": "mild"
      },
      {
        "name": "Influenza",
        "probability": 0.30,
        "severity": "moderate"
      }
    ],
    "recommendations": [
      "Rest and stay hydrated",
      "Monitor temperature",
      "Consult doctor if symptoms worsen"
    ],
    "urgency": "monitor",
    "disclaimer": "This is not a medical diagnosis. Consult a healthcare professional."
  }
}
```

## 📊 Rate Limiting

All APIs are rate-limited to prevent abuse:

- **Authenticated Users**: 100 requests per minute
- **Unauthenticated**: 20 requests per minute
- **AI Endpoints**: 10 requests per minute

Rate limit headers:
```http
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1704711600
```

## 🚨 Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `VALIDATION_ERROR` | 400 | Invalid input data |
| `UNAUTHORIZED` | 401 | Missing or invalid authentication |
| `FORBIDDEN` | 403 | Insufficient permissions |
| `NOT_FOUND` | 404 | Resource not found |
| `RATE_LIMITED` | 429 | Too many requests |
| `INTERNAL_ERROR` | 500 | Server error |
| `SERVICE_UNAVAILABLE` | 503 | Service temporarily unavailable |

## 📝 Pagination

All list endpoints support pagination:

```http
GET /ia2good/cases?page=2&per_page=50
```

Response includes pagination metadata:
```json
{
  "pagination": {
    "page": 2,
    "per_page": 50,
    "total": 150,
    "pages": 3
  }
}
```

## 🔍 Filtering and Sorting

Most list endpoints support filtering and sorting:

```http
GET /ia2good/cases?status=open&sort_by=urgency_level&order=desc
```

## 📚 OpenAPI/Swagger Documentation

Interactive API documentation is available at:

- **IA2GOOD**: http://localhost:8001/docs
- **Guardian**: http://localhost:8002/docs
- **EduVerify**: http://localhost:8003/docs
- **MedCare**: http://localhost:8004/docs

## 🧪 Testing

### Example with cURL

```bash
# Login
TOKEN=$(curl -X POST http://localhost:8001/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password123"}' \
  | jq -r '.access_token')

# Create a case
curl -X POST http://localhost:8001/ia2good/cases \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "homeless",
    "title": "Help needed",
    "description": "Person needs assistance",
    "location": {"lat": 48.8566, "lng": 2.3522}
  }'
```

### Example with Python

```python
import requests

# Login
response = requests.post("http://localhost:8001/auth/login", json={
    "email": "user@example.com",
    "password": "password123"
})
token = response.json()["access_token"]

# Create a case
headers = {"Authorization": f"Bearer {token}"}
response = requests.post("http://localhost:8001/ia2good/cases", 
    headers=headers,
    json={
        "type": "homeless",
        "title": "Help needed",
        "description": "Person needs assistance",
        "location": {"lat": 48.8566, "lng": 2.3522}
    }
)
print(response.json())
```

## 📞 Support

For API support:
- **Email**: api-support@ia2good.com
- **Documentation**: https://docs.ia2good.com
- **Status Page**: https://status.ia2good.com
