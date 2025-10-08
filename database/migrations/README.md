# IA2GOOD Database Migrations

This directory contains SQL migration files for all IA2GOOD platform modules.

## Migrations

### 001_initial_ia2good_schema.sql
**IA2GOOD Core Module** - Initial database schema including:
- `ia2good_cases` - Humanitarian cases table
- `ia2good_volunteer_profiles` - Volunteer profiles
- `ia2good_case_assignments` - Case assignments to volunteers
- `ia2good_activity_log` - Activity logging
- `ia2good_achievements` - Gamification achievements
- `ia2good_user_achievements` - User achievement unlocks

### 002_guardian_schema.sql
**Guardian-Agent Module** - Protection & Accessibility features for deaf/hard-of-hearing users:
- `guardian_profiles` - User accessibility profiles and preferences
- `guardian_sos_alerts` - Emergency SOS alerts with location tracking
- `guardian_hazard_detections` - Real-time audio hazard detection logs
- `guardian_communication_log` - Speech-to-Text and Text-to-Speech history
- `guardian_emergency_contacts` - Emergency contact management
- `guardian_hazard_feedback_aggregates` - ML model improvement metrics

### 003_eduverify_schema.sql
**EduVerify Interactive Module** - AI-powered educational platform:
- `eduverify_content` - Educational content (text, PDF, video, audio)
- `eduverify_quizzes` - AI-generated quizzes with questions and explanations
- `eduverify_user_progress` - Quiz results and user progress tracking
- `eduverify_fact_checks` - Fact-checking results with sources
- `eduverify_explanations` - Professional explanations by topic and level
- `eduverify_user_analytics` - Learning analytics and personalized recommendations
- `eduverify_live_sessions` - Live lecture recording and fact-checking sessions
- `eduverify_explanation_votes` - Community voting on explanation quality

## Running Migrations

### Execution Order
Migrations must be run in sequence:
1. `001_initial_ia2good_schema.sql` (Core module + user system)
2. `002_guardian_schema.sql` (Guardian accessibility features)
3. `003_eduverify_schema.sql` (EduVerify education features)

### Using psql
```bash
# Run all migrations in order
psql -U your_user -d your_database -f 001_initial_ia2good_schema.sql
psql -U your_user -d your_database -f 002_guardian_schema.sql
psql -U your_user -d your_database -f 003_eduverify_schema.sql
```

### Using a script (recommended)
```bash
#!/bin/bash
DB_NAME="ia2good"
DB_USER="postgres"

for migration in database/migrations/*.sql; do
    if [[ "$migration" != *"README"* ]]; then
        echo "Running migration: $migration"
        psql -U $DB_USER -d $DB_NAME -f "$migration"
    fi
done
```

### Using Alembic (recommended for production)
```bash
alembic revision --autogenerate -m "Initial IA2GOOD schema"
alembic upgrade head
```

## Requirements

- PostgreSQL 12+
- PostGIS extension
- uuid-ossp extension

## Notes

- All tables use UUID primary keys
- PostGIS is used for geolocation features
- Full-text search is enabled on cases
- Automatic timestamp management with triggers
- Soft delete support for cases
