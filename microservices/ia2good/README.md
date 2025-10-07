# IA2GOOD Backend Module

Humanitarian Case Management & Volunteer Matching Platform - Backend Microservice

## Overview

The IA2GOOD module provides a complete backend API for managing humanitarian cases, matching volunteers, and tracking community impact.

## Features

- **Case Management**: Create, update, and manage humanitarian cases (homeless, animal rescue, emergencies)
- **Volunteer Management**: Volunteer profiles with skills, availability, and verification
- **Smart Matching**: AI-powered algorithm to match volunteers with cases (0-100 score)
- **Geolocation**: PostGIS-based geospatial queries for nearby cases and volunteers
- **Gamification**: Achievements, points, and leaderboards
- **Analytics**: Comprehensive statistics and impact metrics
- **Real-time**: WebSocket support for live updates (planned)

## Technology Stack

- **Framework**: FastAPI 0.109+
- **Database**: PostgreSQL 12+ with PostGIS
- **Caching**: Redis
- **Task Queue**: Celery
- **ORM**: SQLAlchemy 2.0+
- **Authentication**: JWT tokens
- **Testing**: pytest

## Project Structure

```
microservices/ia2good/
├── __init__.py
├── main.py                  # FastAPI application
├── config.py                # Configuration
├── api/
│   ├── routes/
│   │   ├── cases.py         # Case endpoints
│   │   ├── volunteers.py    # Volunteer endpoints
│   │   ├── matching.py      # Matching endpoints
│   │   ├── assignments.py   # Assignment endpoints
│   │   ├── geolocation.py   # Geolocation endpoints
│   │   └── analytics.py     # Analytics endpoints
│   └── dependencies.py      # FastAPI dependencies
├── models/                  # SQLAlchemy models
├── schemas/                 # Pydantic schemas
│   ├── case.py
│   ├── volunteer.py
│   └── matching.py
├── services/                # Business logic
│   ├── case_service.py
│   ├── volunteer_service.py
│   ├── matching_service.py
│   ├── ai_classifier.py
│   └── geo_service.py
├── tasks/                   # Celery tasks
│   ├── ai_tasks.py
│   └── notification_tasks.py
├── utils/                   # Utilities
└── tests/                   # Test suite
```

## Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL 12+ with PostGIS extension
- Redis server

### Installation

1. Install dependencies:
```bash
cd microservices/ia2good
pip install -r requirements.txt
```

2. Set up environment variables (create `.env`):
```bash
DATABASE_URL=postgresql://user:password@localhost:5432/ia2good
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=your-secret-key-here
MAPBOX_API_KEY=your-mapbox-api-key
```

3. Run database migrations:
```bash
psql -U your_user -d your_database -f ../../database/migrations/001_initial_ia2good_schema.sql
```

### Running the Server

Development mode:
```bash
python main.py
# or
uvicorn main:app --reload
```

Production mode:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc
- OpenAPI JSON: http://localhost:8000/api/openapi.json

## API Endpoints

### Cases
- `POST /api/v1/ia2good/cases` - Create a case
- `GET /api/v1/ia2good/cases` - List cases with filters
- `GET /api/v1/ia2good/cases/{id}` - Get case details
- `PUT /api/v1/ia2good/cases/{id}` - Update case
- `DELETE /api/v1/ia2good/cases/{id}` - Delete case (soft)
- `GET /api/v1/ia2good/cases/{id}/activity` - Get case activity log

### Volunteers
- `POST /api/v1/ia2good/volunteers` - Create volunteer profile
- `GET /api/v1/ia2good/volunteers` - List volunteers
- `GET /api/v1/ia2good/volunteers/{id}` - Get volunteer details
- `PUT /api/v1/ia2good/volunteers/{id}` - Update volunteer profile
- `GET /api/v1/ia2good/volunteers/me/stats` - Get my statistics

### Matching
- `POST /api/v1/ia2good/matching/recommend` - Get volunteer recommendations
- `POST /api/v1/ia2good/matching/auto-assign` - Auto-assign best match
- `POST /api/v1/ia2good/matching/assign-team` - Assign multi-volunteer team

### Assignments
- `POST /api/v1/ia2good/assignments` - Create assignment
- `GET /api/v1/ia2good/assignments/me` - Get my assignments
- `PUT /api/v1/ia2good/assignments/{id}/accept` - Accept assignment
- `PUT /api/v1/ia2good/assignments/{id}/decline` - Decline assignment
- `PUT /api/v1/ia2good/assignments/{id}/start` - Start assignment
- `PUT /api/v1/ia2good/assignments/{id}/complete` - Complete assignment
- `POST /api/v1/ia2good/assignments/{id}/rate` - Rate assignment

### Geolocation
- `GET /api/v1/ia2good/geolocation/nearby` - Get nearby cases
- `GET /api/v1/ia2good/geolocation/heatmap` - Get heatmap data
- `POST /api/v1/ia2good/geolocation/route` - Calculate optimal route

### Analytics
- `GET /api/v1/ia2good/analytics/volunteer/{id}` - Volunteer analytics
- `GET /api/v1/ia2good/analytics/community` - Community overview
- `GET /api/v1/ia2good/analytics/impact` - Impact metrics
- `GET /api/v1/ia2good/analytics/leaderboard` - Volunteer leaderboard
- `GET /api/v1/ia2good/analytics/dashboard` - Dashboard statistics

## Matching Algorithm

The smart matching algorithm calculates a score (0-100) based on:

1. **Skills Matching** (0-40 points): Required skills vs available skills
2. **Distance Proximity** (0-30 points): Geographic distance to case
3. **Availability** (0-15 points): Current availability status
4. **Reliability History** (0-15 points): Past performance and ratings

## Testing

Run tests:
```bash
pytest
```

With coverage:
```bash
pytest --cov=. --cov-report=html
```

## Development

Format code:
```bash
black .
isort .
```

Lint:
```bash
flake8 .
mypy .
```

## Contributing

1. Create a feature branch
2. Make changes
3. Add tests
4. Run linters and tests
5. Submit pull request

## License

MIT License

## Status

**Current Phase**: Phase 1 - Module Structure Setup ✅

**Next Steps**:
- Phase 2: Implement database models
- Phase 3: Implement service layer
- Phase 4: Complete API endpoints
- Phase 5: Add comprehensive tests

## Contact

For questions or support, contact the development team.
