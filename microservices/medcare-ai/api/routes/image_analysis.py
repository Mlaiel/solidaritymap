"""
Image Analysis API Routes
"""
from fastapi import APIRouter, UploadFile, File, HTTPException, status
from typing import Dict, Any
import os
import uuid
from services.image_analyzer import MedicalImageAnalyzer
from config import settings

router = APIRouter()
image_analyzer = MedicalImageAnalyzer(models_path=settings.ML_MODELS_PATH)


@router.post("/image/analyze", response_model=Dict[str, Any])
async def analyze_medical_image(
    image: UploadFile = File(...),
    image_type: str = "skin"
):
    """
    Analyze medical image using AI
    
    - **image**: Medical image file (JPEG, PNG)
    - **image_type**: Type of image ('skin', 'xray', 'mri', etc.)
    
    Supported types:
    - skin: Dermatology analysis (eczema, psoriasis, melanoma, etc.)
    - xray: Chest X-ray analysis (pneumonia, fractures, etc.)
    """
    if image_type not in ['skin', 'xray']:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported image type: {image_type}. Supported: skin, xray"
        )
    
    # Validate file type
    if not image.content_type.startswith('image/'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File must be an image"
        )
    
    try:
        # Save uploaded file temporarily
        upload_dir = settings.UPLOAD_DIR
        os.makedirs(upload_dir, exist_ok=True)
        
        file_extension = image.filename.split('.')[-1]
        temp_filename = f"{uuid.uuid4()}.{file_extension}"
        temp_filepath = os.path.join(upload_dir, temp_filename)
        
        with open(temp_filepath, "wb") as f:
            content = await image.read()
            f.write(content)
        
        # Validate image
        if not image_analyzer.validate_image(temp_filepath, image_type):
            os.remove(temp_filepath)
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid image file"
            )
        
        # Analyze image
        if image_type == 'skin':
            result = image_analyzer.analyze_skin_condition(temp_filepath)
        elif image_type == 'xray':
            result = image_analyzer.analyze_xray(temp_filepath)
        else:
            result = {'error': 'Unsupported image type'}
        
        # Cleanup
        os.remove(temp_filepath)
        
        if 'error' in result:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=result['error']
            )
        
        return {
            'status': 'success',
            'analysis': result,
            'image_type': image_type
        }
    
    except HTTPException:
        raise
    except Exception as e:
        # Cleanup on error
        if os.path.exists(temp_filepath):
            os.remove(temp_filepath)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Image analysis failed: {str(e)}"
        )


@router.get("/image/supported-types", response_model=Dict[str, Any])
async def get_supported_image_types():
    """
    Get list of supported medical image types for analysis
    """
    return {
        'supported_types': [
            {
                'type': 'skin',
                'description': 'Dermatology - skin conditions analysis',
                'conditions': ['eczema', 'psoriasis', 'acne', 'melanoma', 'rash', 'burn']
            },
            {
                'type': 'xray',
                'description': 'Radiology - chest X-ray analysis',
                'findings': ['pneumonia', 'pneumothorax', 'fracture', 'pleural_effusion', 'cardiomegaly']
            }
        ]
    }
