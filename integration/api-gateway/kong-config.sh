# API Gateway Configuration
# Kong Gateway routing rules for 4 modules integration

# Install Kong Gateway
# docker run -d --name kong-gateway \
#   -e "KONG_DATABASE=off" \
#   -e "KONG_PROXY_ACCESS_LOG=/dev/stdout" \
#   -e "KONG_ADMIN_ACCESS_LOG=/dev/stdout" \
#   -e "KONG_PROXY_ERROR_LOG=/dev/stderr" \
#   -e "KONG_ADMIN_ERROR_LOG=/dev/stderr" \
#   -e "KONG_ADMIN_LISTEN=0.0.0.0:8001" \
#   -p 8000:8000 \
#   -p 8001:8001 \
#   kong:3.4

# Routes Configuration for 4 Modules

# IA2GOOD Module
curl -i -X POST http://localhost:8001/services \
  --data name=ia2good-service \
  --data url='http://ia2good-api:8001'

curl -i -X POST http://localhost:8001/services/ia2good-service/routes \
  --data 'paths[]=/api/ia2good' \
  --data name=ia2good-route

# Guardian Module
curl -i -X POST http://localhost:8001/services \
  --data name=guardian-service \
  --data url='http://guardian-api:8002'

curl -i -X POST http://localhost:8001/services/guardian-service/routes \
  --data 'paths[]=/api/guardian' \
  --data name=guardian-route

# EduVerify Module
curl -i -X POST http://localhost:8001/services \
  --data name=eduverify-service \
  --data url='http://eduverify-api:8003'

curl -i -X POST http://localhost:8001/services/eduverify-service/routes \
  --data 'paths[]=/api/eduverify' \
  --data name=eduverify-route

# MedCare Module
curl -i -X POST http://localhost:8001/services \
  --data name=medcare-service \
  --data url='http://medcare-api:8004'

curl -i -X POST http://localhost:8001/services/medcare-service/routes \
  --data 'paths[]=/api/medcare' \
  --data name=medcare-route

# Add Rate Limiting (100 requests per minute per IP)
curl -i -X POST http://localhost:8001/plugins \
  --data name=rate-limiting \
  --data config.minute=100 \
  --data config.policy=local

# Add CORS
curl -i -X POST http://localhost:8001/plugins \
  --data name=cors \
  --data config.origins='*' \
  --data config.methods='GET,POST,PUT,DELETE,PATCH,OPTIONS' \
  --data config.headers='Accept,Authorization,Content-Type' \
  --data config.credentials=true \
  --data config.max_age=3600

# Add Request Transformer (add headers)
curl -i -X POST http://localhost:8001/plugins \
  --data name=request-transformer \
  --data config.add.headers='X-Gateway:iacherie'

# Add Logging
curl -i -X POST http://localhost:8001/plugins \
  --data name=file-log \
  --data config.path=/var/log/kong/access.log

# JWT Authentication (for protected routes)
curl -i -X POST http://localhost:8001/plugins \
  --data name=jwt
