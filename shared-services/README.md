# IA2GOOD Shared Services

This directory contains reusable services shared across all microservices in the IA2GOOD platform.

## Services Overview

### 🔐 Authentication (`authentication/`)
OAuth2 + JWT authentication with MFA and RBAC support.

**Features**:
- JWT token generation and validation
- Password hashing with bcrypt
- Multi-factor authentication (2FA) using TOTP
- Role-based access control (RBAC)
- Social login support

**Usage**:
```python
from shared_services.authentication import create_access_token, verify_password

# Create token
token = create_access_token({"sub": user_id})

# Verify password
is_valid = verify_password(plain_password, hashed_password)
```

### 📬 Notifications (`notifications/`)
Multi-channel notification system.

**Channels**:
- Push notifications (Firebase Cloud Messaging)
- SMS (Twilio)
- Email (SendGrid)
- WebSocket (real-time)

**Usage**:
```python
from shared_services.notifications import send_email, send_sms

# Send email
await send_email(
    to_email="user@example.com",
    subject="Welcome!",
    html_content="<h1>Welcome to IA2GOOD</h1>"
)

# Send SMS
await send_sms(
    phone_number="+1234567890",
    message="Your verification code: 123456"
)
```

### 📁 File Storage (`file-storage/`)
S3/MinIO-based file storage with validation and virus scanning.

**Features**:
- S3/MinIO integration
- File type validation
- Size limits
- Virus scanning (ClamAV)
- Presigned URLs

**Usage**:
```python
from shared_services.file_storage import upload_file, validate_image

# Validate file
validate_image(file_content, "image.jpg")

# Upload file
result = await upload_file(file_obj, "uploads/image.jpg", "image/jpeg")
```

### 🤖 AI Orchestration (`ai-orchestration/`)
Multi-provider AI service with caching and fallback.

**Features**:
- Multiple LLM providers (OpenAI, Anthropic, Google)
- Response caching
- Automatic fallback
- Rate limiting

**Usage**:
```python
from shared_services.ai_orchestration import route_llm_request

# Make AI request
response = await route_llm_request(
    prompt="Translate this to French: Hello",
    model="gpt-4",
    provider="openai"
)
```

### 📊 Analytics (`analytics/`)
Event tracking and metrics aggregation.

**Features**:
- Event collection
- Metrics aggregation
- Dashboard API
- Time-series data

**Usage**:
```python
from shared_services.analytics import track_event

# Track event
await track_event(
    event_type="user_login",
    user_id="user-123",
    module="ia2good",
    properties={"ip_address": "192.168.1.1"}
)
```

## Configuration

All services are configured via environment variables. See `.env.example` for the complete list.

### Authentication
```bash
SECRET_KEY=your-secret-key
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Notifications
```bash
TWILIO_ACCOUNT_SID=AC...
TWILIO_AUTH_TOKEN=...
SENDGRID_API_KEY=SG...
FCM_SERVER_KEY=...
```

### File Storage
```bash
S3_ENDPOINT=http://localhost:9000
S3_ACCESS_KEY=minioadmin
S3_SECRET_KEY=minioadmin
S3_BUCKET_NAME=ia2good-files
```

### AI Services
```bash
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_AI_API_KEY=...
AI_CACHE_ENABLED=true
```

## Testing

Each service includes comprehensive tests:

```bash
# Run all tests
pytest tests/unit/shared_services/

# Run specific service tests
pytest tests/unit/shared_services/test_authentication.py
pytest tests/unit/shared_services/test_notifications.py
```

## Development

### Adding a New Service

1. Create a new directory under `shared-services/`
2. Add `__init__.py` with exports
3. Implement service modules
4. Add tests
5. Update this README
6. Add environment variables to `.env.example`

### Code Style

- Use **Black** for formatting
- Use **type hints** for all functions
- Write **docstrings** for all public functions
- Follow **PEP 8** guidelines

```bash
# Format code
black shared-services/

# Check types
mypy shared-services/

# Lint
flake8 shared-services/
```

## Architecture

```
shared-services/
├── authentication/
│   ├── __init__.py       # Exports
│   ├── jwt_handler.py    # JWT operations
│   ├── password.py       # Password hashing
│   ├── oauth2.py         # OAuth2 implementation
│   ├── mfa.py            # 2FA/MFA
│   └── rbac.py           # Role-based access
├── notifications/
│   ├── __init__.py
│   ├── push_service.py   # Push notifications
│   ├── sms_service.py    # SMS via Twilio
│   ├── email_service.py  # Email via SendGrid
│   └── websocket_service.py  # WebSocket
├── file-storage/
│   ├── __init__.py
│   ├── s3_handler.py     # S3/MinIO operations
│   ├── file_validator.py # File validation
│   └── virus_scanner.py  # Virus scanning
├── ai-orchestration/
│   ├── __init__.py
│   ├── llm_router.py     # LLM routing
│   ├── model_cache.py    # Response caching
│   └── fallback_handler.py  # Fallback logic
└── analytics/
    ├── __init__.py
    ├── event_collector.py    # Event tracking
    ├── metrics_aggregator.py # Metrics
    └── dashboard_api.py      # Dashboard API
```

## Dependencies

See `requirements.txt` for the complete list. Key dependencies:

- **FastAPI**: Web framework
- **SQLAlchemy**: Database ORM
- **Redis**: Caching and queues
- **boto3**: AWS S3 client
- **python-jose**: JWT handling
- **passlib**: Password hashing
- **twilio**: SMS service
- **sendgrid**: Email service

## Performance Considerations

### Caching
- AI responses are cached by default (1 hour TTL)
- Use Redis for distributed caching
- Configure TTL based on use case

### Rate Limiting
- Implement rate limiting for AI services
- Use Redis for rate limit tracking
- Configure limits per provider

### Connection Pooling
- Database connection pooling (SQLAlchemy)
- Redis connection pooling
- S3 client connection reuse

## Security

### Best Practices
1. **Never log sensitive data** (passwords, tokens, API keys)
2. **Validate all inputs** before processing
3. **Use HTTPS** for all external communications
4. **Rotate secrets** regularly
5. **Scan for vulnerabilities** regularly
6. **Use secure random** for tokens and codes
7. **Implement rate limiting** to prevent abuse

### Secret Management
- Use environment variables for secrets
- Never commit secrets to version control
- Use secret management tools (AWS Secrets Manager, HashiCorp Vault)
- Rotate secrets regularly

## Monitoring

### Metrics
- Request count
- Response time
- Error rate
- Cache hit rate

### Logging
- Structured JSON logs
- Log levels: DEBUG, INFO, WARNING, ERROR
- Correlation IDs for request tracing

### Alerting
- Error rate threshold alerts
- Performance degradation alerts
- Service availability alerts

## Contributing

1. Create a feature branch
2. Implement changes with tests
3. Run linters and tests
4. Submit pull request
5. Request code review

## License

See the main project LICENSE file.

## Support

For issues or questions:
- Create an issue on GitHub
- Contact the team on Slack
- See documentation at docs/
