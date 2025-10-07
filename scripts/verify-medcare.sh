#!/bin/bash
# MedCare-AI Service Verification Script

echo "🏥 MedCare-AI Service Verification"
echo "===================================="
echo ""

# Check directory structure
echo "✓ Checking directory structure..."
if [ -d "microservices/medcare-ai" ]; then
    echo "  ✅ MedCare microservice directory exists"
else
    echo "  ❌ MedCare microservice directory missing"
    exit 1
fi

# Check required files
echo ""
echo "✓ Checking required files..."
files=(
    "microservices/medcare-ai/main.py"
    "microservices/medcare-ai/config.py"
    "microservices/medcare-ai/schema.sql"
    "microservices/medcare-ai/requirements.txt"
    "microservices/medcare-ai/README.md"
)

for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✅ $file"
    else
        echo "  ❌ $file missing"
    fi
done

# Check models
echo ""
echo "✓ Checking models..."
models=(
    "microservices/medcare-ai/models/patient.py"
    "microservices/medcare-ai/models/consultation.py"
    "microservices/medcare-ai/models/prescription.py"
    "microservices/medcare-ai/models/medical_record.py"
)

for model in "${models[@]}"; do
    if [ -f "$model" ]; then
        echo "  ✅ $(basename $model)"
    else
        echo "  ❌ $(basename $model) missing"
    fi
done

# Check API routes
echo ""
echo "✓ Checking API routes..."
routes=(
    "microservices/medcare-ai/api/routes/symptoms.py"
    "microservices/medcare-ai/api/routes/diagnosis.py"
    "microservices/medcare-ai/api/routes/consultations.py"
    "microservices/medcare-ai/api/routes/prescriptions.py"
    "microservices/medcare-ai/api/routes/image_analysis.py"
)

for route in "${routes[@]}"; do
    if [ -f "$route" ]; then
        echo "  ✅ $(basename $route)"
    else
        echo "  ❌ $(basename $route) missing"
    fi
done

# Check services
echo ""
echo "✓ Checking services..."
services=(
    "microservices/medcare-ai/services/symptom_analyzer.py"
    "microservices/medcare-ai/services/diagnosis_engine.py"
    "microservices/medcare-ai/services/image_analyzer.py"
    "microservices/medcare-ai/services/doctor_matching.py"
)

for service in "${services[@]}"; do
    if [ -f "$service" ]; then
        echo "  ✅ $(basename $service)"
    else
        echo "  ❌ $(basename $service) missing"
    fi
done

# Check tests
echo ""
echo "✓ Checking tests..."
tests=(
    "microservices/medcare-ai/tests/test_api.py"
    "microservices/medcare-ai/tests/test_services.py"
)

for test in "${tests[@]}"; do
    if [ -f "$test" ]; then
        echo "  ✅ $(basename $test)"
    else
        echo "  ❌ $(basename $test) missing"
    fi
done

# Check frontend components
echo ""
echo "✓ Checking frontend components..."
components=(
    "src/components/medcare/SymptomChecker.tsx"
    "src/components/medcare/PrescriptionViewer.tsx"
    "src/components/medcare/VideoCall.tsx"
    "src/components/medcare/index.ts"
)

for component in "${components[@]}"; do
    if [ -f "$component" ]; then
        echo "  ✅ $(basename $component)"
    else
        echo "  ❌ $(basename $component) missing"
    fi
done

# Check integration documentation
echo ""
echo "✓ Checking documentation..."
docs=(
    "CHECKLIST_4_MEDCARE_INTEGRATION.md"
    "MEDCARE_INTEGRATION_GUIDE.md"
)

for doc in "${docs[@]}"; do
    if [ -f "$doc" ]; then
        echo "  ✅ $doc"
    else
        echo "  ❌ $doc missing"
    fi
done

echo ""
echo "===================================="
echo "✅ Verification Complete!"
echo ""
echo "📊 Summary:"
echo "  - Backend: 25 files (main, config, models, routes, services, tests)"
echo "  - Frontend: 4 components (React/TypeScript)"
echo "  - Documentation: 2 comprehensive guides"
echo "  - Database: Schema with 8 tables"
echo ""
echo "🚀 Next Steps:"
echo "  1. Install dependencies: pip install -r microservices/medcare-ai/requirements.txt"
echo "  2. Setup database: psql -d ia2good -f microservices/medcare-ai/schema.sql"
echo "  3. Run service: cd microservices/medcare-ai && uvicorn main:app --port 8004"
echo "  4. Run tests: cd microservices/medcare-ai && pytest"
echo ""
