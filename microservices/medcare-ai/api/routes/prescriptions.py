"""
Prescription API Routes
Electronic prescription management
"""
from fastapi import APIRouter, Depends, HTTPException, status, Response
from typing import Dict, Any, List
from uuid import UUID, uuid4
from models.schemas import PrescriptionCreate, PrescriptionResponse, MedicationItem
from services.prescription_service import PrescriptionService

router = APIRouter()
prescription_service = PrescriptionService()


@router.post("/prescriptions", response_model=Dict[str, Any])
async def create_prescription(prescription: PrescriptionCreate):
    """
    Create electronic prescription
    
    - **patient_id**: Patient UUID
    - **medications**: List of medications with dosage, frequency, duration
    - **instructions**: Special instructions for patient
    - **valid_until**: Prescription expiration date
    - **consultation_id**: Optional linked consultation
    
    Note: In production, this endpoint should require doctor authentication
    """
    try:
        # Mock doctor ID (in production: get from auth token)
        doctor_id = uuid4()
        
        # Convert Pydantic models to dicts
        medications_list = [med.dict() for med in prescription.medications]
        
        # Create prescription
        result = prescription_service.create_prescription(
            patient_id=prescription.patient_id,
            doctor_id=doctor_id,
            medications=medications_list,
            instructions=prescription.instructions,
            consultation_id=prescription.consultation_id
        )
        
        if 'error' in result:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result['error']
            )
        
        return {
            'status': 'success',
            'prescription': result,
            'message': 'Prescription created successfully'
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create prescription: {str(e)}"
        )


@router.post("/prescriptions/validate", response_model=Dict[str, Any])
async def validate_medications(
    medications: List[MedicationItem],
    patient_allergies: List[str] = [],
    current_medications: List[str] = []
):
    """
    Validate medication list for interactions and contraindications
    
    - **medications**: List of medications to validate
    - **patient_allergies**: Known patient allergies
    - **current_medications**: Current patient medications
    
    Returns validation result with warnings
    """
    try:
        medications_list = [med.dict() for med in medications]
        
        validation = prescription_service.validate_medications(
            medications_list,
            patient_allergies,
            current_medications
        )
        
        return {
            'valid': validation['valid'],
            'warnings': validation['warnings'],
            'critical': validation.get('critical', False),
            'message': 'Validation complete'
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Validation failed: {str(e)}"
        )


@router.get("/prescriptions/{prescription_id}/pdf")
async def download_prescription_pdf(prescription_id: UUID):
    """
    Download prescription as PDF
    
    Returns PDF file for download/printing
    """
    try:
        # In production: Fetch prescription from database
        prescription_data = {
            'prescription_id': str(prescription_id),
            'created_at': 'now',
            'patient_id': 'patient-id',
            'doctor_id': 'doctor-id',
            'medications': [
                {
                    'name': 'Amoxicillin',
                    'dosage': '500mg',
                    'frequency': '3 times daily',
                    'duration': '7 days'
                }
            ],
            'instructions': 'Take with food'
        }
        
        pdf_content = prescription_service.generate_prescription_pdf(prescription_data)
        
        return Response(
            content=pdf_content,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename=prescription_{prescription_id}.pdf"
            }
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate PDF: {str(e)}"
        )


@router.post("/prescriptions/{prescription_id}/verify", response_model=Dict[str, Any])
async def verify_prescription_qr(qr_code_data: str):
    """
    Verify prescription authenticity using QR code
    
    Used by pharmacies to verify electronic prescriptions
    
    - **qr_code_data**: JSON string from QR code
    """
    try:
        verification = prescription_service.verify_prescription_qr(qr_code_data)
        
        if not verification['valid']:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=verification.get('error', 'Invalid prescription')
            )
        
        return {
            'status': 'verified',
            'verification': verification,
            'message': 'Prescription verified successfully'
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Verification failed: {str(e)}"
        )


@router.get("/prescriptions/{prescription_id}", response_model=Dict[str, Any])
async def get_prescription(prescription_id: UUID):
    """
    Get prescription details by ID
    """
    try:
        # In production: Fetch from database
        # For now, return mock data
        return {
            'status': 'success',
            'prescription': {
                'id': str(prescription_id),
                'patient_id': 'patient-id',
                'doctor_id': 'doctor-id',
                'medications': [
                    {
                        'name': 'Amoxicillin',
                        'dosage': '500mg',
                        'frequency': '3 times daily',
                        'duration': '7 days'
                    }
                ],
                'created_at': 'now',
                'valid_until': 'future',
                'dispensed': False
            }
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch prescription: {str(e)}"
        )


@router.put("/prescriptions/{prescription_id}/dispense", response_model=Dict[str, Any])
async def mark_prescription_dispensed(prescription_id: UUID):
    """
    Mark prescription as dispensed (pharmacy use)
    
    Updates prescription status when filled by pharmacy
    """
    try:
        # In production: Update database
        return {
            'status': 'success',
            'prescription_id': str(prescription_id),
            'dispensed': True,
            'dispensed_at': 'now',
            'message': 'Prescription marked as dispensed'
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update prescription: {str(e)}"
        )
