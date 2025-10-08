# MedCare Integration Guide

## API Gateway Configuration

### Kong Gateway Routes

Add the following routes to your Kong Gateway configuration:

```yaml
# MedCare-AI Service Routes
services:
  - name: medcare-ai
    url: http://medcare-ai:8004
    routes:
      - name: medcare-symptoms
        paths:
          - /api/medcare/symptoms
        methods:
          - GET
          - POST
          - PUT
          - DELETE
        
      - name: medcare-diagnosis
        paths:
          - /api/medcare/diagnosis
        methods:
          - GET
          - POST
        
      - name: medcare-consultations
        paths:
          - /api/medcare/consultations
        methods:
          - GET
          - POST
          - PUT
        
      - name: medcare-prescriptions
        paths:
          - /api/medcare/prescriptions
        methods:
          - GET
          - POST
          - PUT
        
      - name: medcare-images
        paths:
          - /api/medcare/images
        methods:
          - GET
          - POST
```

### Nginx Configuration (Alternative)

```nginx
# MedCare-AI Microservice
location /api/medcare/ {
    proxy_pass http://medcare-ai:8004/medcare/;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    
    # WebSocket support for video calls
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    
    # Increase timeout for long consultations
    proxy_read_timeout 3600s;
    proxy_send_timeout 3600s;
}
```

## Shared Database Schema Extensions

### Cross-Module User Tracking

```sql
-- Extend users table for cross-module tracking
ALTER TABLE users ADD COLUMN IF NOT EXISTS active_modules VARCHAR(50)[] DEFAULT '{}';

-- Update active modules for users
UPDATE users SET active_modules = 
  CASE 
    WHEN active_modules IS NULL THEN ARRAY['ia2good', 'guardian', 'eduverify', 'medcare']
    ELSE array_append(active_modules, 'medcare')
  END;

-- Add module-specific preferences
ALTER TABLE users ADD COLUMN IF NOT EXISTS module_preferences JSONB DEFAULT '{}'::jsonb;

-- Example preferences structure:
-- {
--   "ia2good": {"notifications": true, "language": "en"},
--   "guardian": {"audio_alerts": true, "vibration": true},
--   "eduverify": {"difficulty_level": "intermediate"},
--   "medcare": {"consultation_reminders": true, "prescription_notifications": true}
-- }
```

### Cross-Module Analytics

```sql
-- Create table for tracking user activity across all modules
CREATE TABLE IF NOT EXISTS cross_module_analytics (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    module VARCHAR(50) NOT NULL CHECK (module IN ('ia2good', 'guardian', 'eduverify', 'medcare')),
    action VARCHAR(100) NOT NULL,
    metadata JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_analytics_user ON cross_module_analytics(user_id);
CREATE INDEX idx_analytics_module ON cross_module_analytics(module);
CREATE INDEX idx_analytics_created ON cross_module_analytics(created_at DESC);

-- Analytics views
CREATE OR REPLACE VIEW user_activity_summary AS
SELECT 
    user_id,
    module,
    COUNT(*) as action_count,
    MAX(created_at) as last_activity,
    MIN(created_at) as first_activity
FROM cross_module_analytics
GROUP BY user_id, module;
```

## Unified Authentication

### JWT Token Structure

```json
{
  "user_id": "uuid",
  "email": "user@example.com",
  "roles": [
    "ia2good_volunteer",
    "guardian_user",
    "eduverify_student",
    "medcare_patient"
  ],
  "active_modules": ["ia2good", "guardian", "eduverify", "medcare"],
  "permissions": {
    "ia2good": ["case.read", "case.create"],
    "guardian": ["alert.create", "hazard.read"],
    "eduverify": ["quiz.take", "document.upload"],
    "medcare": ["symptom.report", "consultation.request", "prescription.view"]
  },
  "iat": 1234567890,
  "exp": 1234654290
}
```

### Role-Based Access Control (RBAC)

#### Available Roles

**IA2GOOD Module:**
- `ia2good_volunteer` - Can view and claim cases
- `ia2good_coordinator` - Can manage volunteers and cases
- `ia2good_admin` - Full access

**Guardian Module:**
- `guardian_user` - Basic hazard detection features
- `guardian_premium` - Advanced features and analytics

**EduVerify Module:**
- `eduverify_student` - Take quizzes, upload documents
- `eduverify_teacher` - Create content, grade quizzes
- `eduverify_admin` - Manage courses and users

**MedCare Module:**
- `medcare_patient` - Report symptoms, request consultations
- `medcare_doctor` - Conduct consultations, create prescriptions
- `medcare_pharmacist` - Verify prescriptions
- `medcare_admin` - Manage healthcare providers

#### Middleware Implementation

```python
# shared/auth/middleware.py
from fastapi import HTTPException, status
from typing import List

def require_roles(required_roles: List[str]):
    """
    Decorator to require specific roles for endpoint access
    
    Usage:
        @router.get("/admin")
        @require_roles(["medcare_doctor", "medcare_admin"])
        async def admin_endpoint():
            pass
    """
    def decorator(func):
        async def wrapper(*args, **kwargs):
            # Get user from token (injected by auth middleware)
            user = kwargs.get('current_user')
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Not authenticated"
                )
            
            # Check if user has any of the required roles
            user_roles = set(user.get('roles', []))
            if not any(role in user_roles for role in required_roles):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"Requires one of: {', '.join(required_roles)}"
                )
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator
```

## Environment Variables

### Shared Configuration

```bash
# Database (Shared)
DATABASE_URL=postgresql://user:pass@postgres:5432/ia2good

# Redis (Shared)
REDIS_URL=redis://redis:6379

# JWT (Shared)
JWT_SECRET=your-super-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24

# Services URLs
IA2GOOD_SERVICE_URL=http://ia2good:8001
GUARDIAN_SERVICE_URL=http://guardian-agent:8002
EDUVERIFY_SERVICE_URL=http://eduverify:8003
MEDCARE_SERVICE_URL=http://medcare-ai:8004

# API Gateway
API_GATEWAY_URL=http://kong:8000

# Monitoring (Shared)
SENTRY_DSN=https://your-sentry-dsn
LOG_LEVEL=INFO
```

## Docker Compose Integration

Add MedCare to existing docker-compose.yml:

```yaml
services:
  # ... existing services ...
  
  medcare-ai:
    build:
      context: ./microservices/medcare-ai
      dockerfile: Dockerfile
    ports:
      - "8004:8004"
    environment:
      - DATABASE_URL=postgresql://postgres:postgres@postgres:5432/ia2good
      - REDIS_URL=redis://redis:6379
      - JWT_SECRET=${JWT_SECRET}
      - ML_MODELS_PATH=/app/ml_models
      - TWILIO_ACCOUNT_SID=${TWILIO_ACCOUNT_SID}
      - TWILIO_API_KEY=${TWILIO_API_KEY}
      - TWILIO_API_SECRET=${TWILIO_API_SECRET}
    depends_on:
      - postgres
      - redis
    volumes:
      - ./microservices/medcare-ai:/app
      - medcare-uploads:/app/uploads
    networks:
      - ia2good-network
    restart: unless-stopped

volumes:
  medcare-uploads:

networks:
  ia2good-network:
    driver: bridge
```

## Kubernetes Deployment

```yaml
# k8s/medcare-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: medcare-ai
  namespace: ia2good
spec:
  replicas: 3
  selector:
    matchLabels:
      app: medcare-ai
  template:
    metadata:
      labels:
        app: medcare-ai
    spec:
      containers:
      - name: medcare-ai
        image: ia2good/medcare-ai:latest
        ports:
        - containerPort: 8004
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: ia2good-secrets
              key: database-url
        - name: JWT_SECRET
          valueFrom:
            secretKeyRef:
              name: ia2good-secrets
              key: jwt-secret
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "2Gi"
            cpu: "1000m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8004
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8004
          initialDelaySeconds: 5
          periodSeconds: 5

---
apiVersion: v1
kind: Service
metadata:
  name: medcare-ai
  namespace: ia2good
spec:
  selector:
    app: medcare-ai
  ports:
  - port: 8004
    targetPort: 8004
  type: ClusterIP

---
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: medcare-ai-hpa
  namespace: ia2good
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: medcare-ai
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
```

## Testing Integration

### Health Check All Services

```bash
#!/bin/bash
# scripts/check-all-services.sh

services=(
  "ia2good:8001"
  "guardian-agent:8002"
  "eduverify:8003"
  "medcare-ai:8004"
)

echo "Checking all microservices health..."
for service in "${services[@]}"; do
  IFS=':' read -r name port <<< "$service"
  echo -n "Checking $name... "
  
  if curl -f -s "http://localhost:$port/health" > /dev/null; then
    echo "✅ Healthy"
  else
    echo "❌ Unhealthy"
  fi
done
```

## Next Steps

1. ✅ Configure API Gateway routes
2. ✅ Apply database schema extensions
3. ✅ Update JWT token structure
4. ✅ Deploy MedCare service
5. ✅ Test end-to-end cross-module workflows
6. ✅ Configure monitoring and alerting
7. ✅ Load testing with all modules
8. ✅ Security audit
9. ✅ Production deployment preparation

---

**Version**: 1.0.0  
**Last Updated**: January 2025
