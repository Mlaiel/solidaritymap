"""
Medical Image Analyzer Service
Computer Vision for medical image analysis
"""
from typing import Dict, List, Any, Optional
import os
from PIL import Image
import numpy as np


class MedicalImageAnalyzer:
    """Service for analyzing medical images using AI/ML"""
    
    def __init__(self, models_path: str = "ml_models"):
        self.models_path = models_path
        
        # Skin condition classes
        self.skin_classes = [
            'eczema', 'psoriasis', 'acne', 'melanoma', 'rash', 
            'burn', 'normal', 'dermatitis', 'hives'
        ]
        
        # X-ray analysis classes
        self.xray_classes = [
            'normal', 'pneumonia', 'pneumothorax', 'fracture',
            'pleural_effusion', 'cardiomegaly'
        ]
        
    def analyze_skin_condition(self, image_path: str) -> Dict[str, Any]:
        """
        Analyze skin condition from image
        
        Uses CNN (ResNet50 fine-tuned) for dermatology classification
        In production, this would load actual trained models
        
        Args:
            image_path: Path to the skin image
            
        Returns:
            Analysis results with predictions and recommendations
        """
        try:
            # Load and preprocess image
            image = Image.open(image_path)
            image = image.resize((224, 224))
            
            # In production: Use actual model
            # model = load_model(self.skin_model_path)
            # predictions = model.predict(preprocessed_image)
            
            # Mock predictions for now
            mock_predictions = self._mock_skin_prediction()
            
            return {
                'image_type': 'skin',
                'predictions': mock_predictions,
                'confidence': mock_predictions[0]['confidence'],
                'primary_diagnosis': mock_predictions[0]['condition'],
                'recommendations': self._get_skin_recommendations(mock_predictions[0]['condition']),
                'requires_specialist': mock_predictions[0]['confidence'] < 0.7
            }
        except Exception as e:
            return {
                'error': f"Image analysis failed: {str(e)}",
                'image_type': 'skin'
            }
    
    def analyze_xray(self, image_path: str) -> Dict[str, Any]:
        """
        Analyze X-ray image for abnormalities
        
        Uses CNN trained on chest X-ray datasets
        
        Args:
            image_path: Path to the X-ray image
            
        Returns:
            Analysis results with findings
        """
        try:
            # Load and preprocess image
            image = Image.open(image_path).convert('L')  # Convert to grayscale
            image = image.resize((256, 256))
            
            # In production: Use actual model
            # model = load_model(self.xray_model_path)
            # predictions = model.predict(preprocessed_image)
            
            # Mock predictions for now
            mock_predictions = self._mock_xray_prediction()
            
            return {
                'image_type': 'xray',
                'predictions': mock_predictions,
                'confidence': mock_predictions[0]['confidence'],
                'primary_finding': mock_predictions[0]['finding'],
                'recommendations': self._get_xray_recommendations(mock_predictions[0]['finding']),
                'requires_urgent_attention': mock_predictions[0]['finding'] != 'normal'
            }
        except Exception as e:
            return {
                'error': f"X-ray analysis failed: {str(e)}",
                'image_type': 'xray'
            }
    
    def validate_image(self, image_path: str, image_type: str) -> bool:
        """
        Validate that image is appropriate for analysis
        
        Args:
            image_path: Path to image file
            image_type: Type of medical image ('skin', 'xray', etc.)
            
        Returns:
            True if valid, False otherwise
        """
        try:
            image = Image.open(image_path)
            
            # Check image dimensions
            width, height = image.size
            if width < 100 or height < 100:
                return False
            
            # Check file size (max 10MB)
            file_size = os.path.getsize(image_path)
            if file_size > 10 * 1024 * 1024:
                return False
            
            # Check format
            if image.format not in ['JPEG', 'PNG', 'JPG']:
                return False
            
            return True
        except Exception:
            return False
    
    def _mock_skin_prediction(self) -> List[Dict[str, Any]]:
        """Mock skin condition predictions (replace with actual model in production)"""
        return [
            {'condition': 'eczema', 'confidence': 0.78, 'icd10': 'L30.9'},
            {'condition': 'dermatitis', 'confidence': 0.15, 'icd10': 'L30.9'},
            {'condition': 'normal', 'confidence': 0.07, 'icd10': None}
        ]
    
    def _mock_xray_prediction(self) -> List[Dict[str, Any]]:
        """Mock X-ray predictions (replace with actual model in production)"""
        return [
            {'finding': 'pneumonia', 'confidence': 0.85, 'icd10': 'J18.9'},
            {'finding': 'normal', 'confidence': 0.10, 'icd10': None},
            {'finding': 'pleural_effusion', 'confidence': 0.05, 'icd10': 'J90'}
        ]
    
    def _get_skin_recommendations(self, condition: str) -> str:
        """Get recommendations based on skin condition"""
        recommendations = {
            'eczema': "Keep skin moisturized, avoid irritants, consider topical corticosteroids. Consult dermatologist.",
            'psoriasis': "Use moisturizers, consider phototherapy. Consult dermatologist for treatment options.",
            'acne': "Keep skin clean, use non-comedogenic products. Consider topical treatments or consult dermatologist.",
            'melanoma': "⚠️ URGENT: This may be serious. Schedule immediate dermatology consultation for biopsy.",
            'rash': "Avoid scratching, use cool compresses. If persistent, consult healthcare provider.",
            'burn': "Cool with water, keep clean, apply antibiotic ointment. Seek medical attention if severe.",
            'normal': "Skin appears healthy. Continue good skincare practices.",
            'dermatitis': "Identify and avoid triggers, use moisturizers. Consult dermatologist if persistent.",
            'hives': "May be allergic reaction. Take antihistamine, seek emergency care if breathing difficulty."
        }
        return recommendations.get(condition, "Consult with a healthcare professional for proper diagnosis.")
    
    def _get_xray_recommendations(self, finding: str) -> str:
        """Get recommendations based on X-ray findings"""
        recommendations = {
            'normal': "No significant abnormalities detected. Continue routine health monitoring.",
            'pneumonia': "⚠️ URGENT: Seek medical attention. You may need antibiotics and follow-up care.",
            'pneumothorax': "🚨 EMERGENCY: Seek immediate medical attention. This condition requires urgent treatment.",
            'fracture': "⚠️ URGENT: Seek medical attention for proper treatment and immobilization.",
            'pleural_effusion': "Seek medical evaluation. Treatment depends on underlying cause.",
            'cardiomegaly': "Consult cardiologist for evaluation. May require further cardiac testing."
        }
        return recommendations.get(finding, "Consult with a radiologist or healthcare professional for interpretation.")
