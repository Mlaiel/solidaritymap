# MedCare-AI Machine Learning Models

## Overview

This directory contains the machine learning models used by the MedCare-AI service for medical diagnosis and image analysis.

## Models

### 1. Symptom Classifier (`symptom_classifier.pkl`)
- **Type**: Random Forest / Neural Network
- **Purpose**: Classify symptoms into medical conditions
- **Input**: Vectorized symptom descriptions (TF-IDF)
- **Output**: Top 3 probable conditions with confidence scores
- **Training Data**: Medical symptom datasets (e.g., Symptom2Disease)
- **Accuracy Target**: >80%

### 2. Skin Condition Model (`skin_condition_model.h5`)
- **Type**: CNN (ResNet50-based)
- **Purpose**: Classify skin conditions from images
- **Architecture**: ResNet50 pretrained on ImageNet, fine-tuned on dermatology datasets
- **Classes**: eczema, psoriasis, acne, melanoma, rash, burn, normal
- **Input**: 224x224 RGB images
- **Output**: Classification with confidence scores
- **Accuracy Target**: >85%
- **Sensitivity for melanoma**: >90% (critical for cancer detection)

### 3. X-Ray Analyzer (`xray_analyzer.h5`)
- **Type**: CNN (DenseNet121-based)
- **Purpose**: Analyze chest X-rays for abnormalities
- **Classes**: normal, pneumonia, tuberculosis, fracture
- **Input**: 224x224 grayscale images
- **Output**: Classification with confidence scores
- **Accuracy Target**: >88%

## Training Scripts

Training scripts are located in the `training/` subdirectory:
- `train_symptom_classifier.py` - Train symptom classification model
- `train_skin_model.py` - Train skin condition CNN
- `train_xray_model.py` - Train X-ray analysis CNN

## Model Loading

Models are loaded on service initialization:

```python
from services.model_loader import ModelLoader

loader = ModelLoader()
symptom_model = loader.load_symptom_classifier()
skin_model = loader.load_skin_model()
xray_model = loader.load_xray_model()
```

## Production Deployment

### Model Storage
- **Development**: Local filesystem
- **Production**: S3/GCS bucket with versioning
- **Fallback**: Rule-based systems if models unavailable

### Model Updates
1. Train new model version
2. Validate on test set
3. A/B test with percentage of traffic
4. Gradual rollout if performance improved
5. Rollback capability maintained

## Datasets

### Symptom Classification
- **Symptom2Disease Dataset**: 1000+ symptoms mapped to conditions
- **Medical dialogue corpora**: Clinical conversation datasets
- **ICD-10 mapping**: Standard medical coding

### Skin Conditions
- **HAM10000**: Human Against Machine with 10000 training images
- **ISIC Archive**: International Skin Imaging Collaboration
- **DermNet**: Comprehensive dermatology image database

### X-Ray Analysis
- **ChestX-ray14**: NIH chest X-ray dataset (112,120 images)
- **CheXpert**: Stanford large dataset of chest radiographs
- **MIMIC-CXR**: Medical imaging database

## Legal & Compliance

⚠️ **Important**: All models must comply with:
- **HIPAA** (Health Insurance Portability and Accountability Act)
- **GDPR** (General Data Protection Regulation)
- **FDA regulations** for medical devices (if applicable)
- **Medical AI guidelines** in deployment regions

### Model Limitations
- Models provide **preliminary diagnosis only**
- **Not a replacement** for professional medical evaluation
- Always include medical disclaimer in user interface
- High-risk conditions must trigger immediate doctor referral

## Performance Monitoring

Models are monitored for:
- Prediction accuracy (tracked via feedback)
- Inference latency (<200ms target)
- False positive/negative rates
- Drift detection (retraining triggers)

## Development Status

### ✅ Ready for Training
- Symptom classifier infrastructure
- Image preprocessing pipelines
- Training scripts scaffolding

### ⏳ Pending
- Actual model training on full datasets
- Hyperparameter tuning
- Production deployment pipeline
- A/B testing framework

### 🚀 Future Enhancements
- Multi-language symptom analysis
- Real-time model updates
- Federated learning for privacy
- Explainable AI (SHAP, LIME) for diagnosis reasoning
