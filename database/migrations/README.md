# IA2GOOD Database Migrations

This directory contains SQL migration files for the IA2GOOD module.

## Migrations

### 001_initial_ia2good_schema.sql
Initial database schema including:
- `ia2good_cases` - Humanitarian cases table
- `ia2good_volunteer_profiles` - Volunteer profiles
- `ia2good_case_assignments` - Case assignments to volunteers
- `ia2good_activity_log` - Activity logging
- `ia2good_achievements` - Gamification achievements
- `ia2good_user_achievements` - User achievement unlocks

## Running Migrations

### Using psql
```bash
psql -U your_user -d your_database -f 001_initial_ia2good_schema.sql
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
