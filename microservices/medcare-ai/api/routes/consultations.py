"""
Consultation API Routes
Telemedicine video consultations
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict, Any, Optional
from uuid import UUID, uuid4
from datetime import datetime
from models.schemas import ConsultationRequest, ConsultationResponse
from services.doctor_matching import DoctorMatchingService, VideoCallService

router = APIRouter()
doctor_matcher = DoctorMatchingService()
video_service = VideoCallService()


@router.post("/consultations/request", response_model=Dict[str, Any])
async def request_consultation(consultation: ConsultationRequest):
    """
    Request a telemedicine consultation
    
    - **symptom_report_id**: Optional linked symptom report
    - **type**: Consultation type (video, chat, phone, in_person)
    - **scheduled_at**: Optional preferred time
    - **notes**: Additional notes
    """
    try:
        # For video consultations, find available doctor
        if consultation.type == 'video':
            # Default to general practice, in production get from symptom analysis
            doctor_match = doctor_matcher.find_available_doctor(
                specialty='general',
                urgency='routine',
                language='en'
            )
            
            if not doctor_match or not doctor_match.get('doctor'):
                return {
                    'status': 'pending',
                    'message': 'No doctors immediately available. You will be notified when a doctor becomes available.',
                    'estimated_wait_time': 60
                }
            
            # Create consultation record
            consultation_id = uuid4()
            
            return {
                'status': 'success',
                'consultation_id': str(consultation_id),
                'doctor': doctor_match['doctor'],
                'estimated_wait_time_minutes': doctor_match['estimated_wait_time_minutes'],
                'consultation_type': consultation.type,
                'message': 'Consultation request accepted. Doctor will join shortly.'
            }
        else:
            # For other consultation types
            consultation_id = uuid4()
            return {
                'status': 'scheduled',
                'consultation_id': str(consultation_id),
                'type': consultation.type,
                'scheduled_at': consultation.scheduled_at,
                'message': 'Consultation scheduled successfully'
            }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Consultation request failed: {str(e)}"
        )


@router.post("/consultations/{consultation_id}/start", response_model=Dict[str, Any])
async def start_consultation(consultation_id: UUID):
    """
    Start a video consultation session
    
    Creates WebRTC room and returns access information
    """
    try:
        # Create video call room
        room_info = video_service.create_room(consultation_id)
        
        return {
            'status': 'started',
            'consultation_id': str(consultation_id),
            'room': room_info,
            'message': 'Video consultation started'
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to start consultation: {str(e)}"
        )


@router.post("/consultations/{consultation_id}/join", response_model=Dict[str, Any])
async def join_consultation(
    consultation_id: UUID,
    participant_id: str,
    role: str = "patient"
):
    """
    Join an existing video consultation
    
    - **participant_id**: User identifier
    - **role**: 'patient' or 'doctor'
    """
    if role not in ['patient', 'doctor']:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Role must be 'patient' or 'doctor'"
        )
    
    try:
        room_id = f"room-{consultation_id}"
        join_info = video_service.join_room(room_id, participant_id, role)
        
        if 'error' in join_info:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=join_info['error']
            )
        
        return {
            'status': 'joined',
            'consultation_id': str(consultation_id),
            'access': join_info,
            'message': f'{role.capitalize()} joined consultation'
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to join consultation: {str(e)}"
        )


@router.put("/consultations/{consultation_id}/complete", response_model=Dict[str, Any])
async def complete_consultation(
    consultation_id: UUID,
    diagnosis: Optional[str] = None,
    notes: Optional[str] = None
):
    """
    Complete a consultation session
    
    - **diagnosis**: Doctor's diagnosis
    - **notes**: Consultation notes
    """
    try:
        # End video room
        room_id = f"room-{consultation_id}"
        video_service.end_room(room_id)
        
        # In production: Update consultation record in database
        
        return {
            'status': 'completed',
            'consultation_id': str(consultation_id),
            'diagnosis': diagnosis,
            'completed_at': datetime.now().isoformat(),
            'message': 'Consultation completed successfully'
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to complete consultation: {str(e)}"
        )


@router.get("/consultations/doctors/available", response_model=Dict[str, Any])
async def get_available_doctors(
    specialty: str = "general",
    language: str = "en"
):
    """
    Get list of available doctors
    
    - **specialty**: Medical specialty (general, cardiology, dermatology, pediatrics)
    - **language**: Preferred language code (en, fr, es, etc.)
    """
    try:
        doctor_match = doctor_matcher.find_available_doctor(
            specialty=specialty,
            urgency='routine',
            language=language
        )
        
        return {
            'available': doctor_match is not None and doctor_match.get('doctor') is not None,
            'doctor': doctor_match.get('doctor') if doctor_match else None,
            'estimated_wait_time_minutes': doctor_match.get('estimated_wait_time_minutes', 0) if doctor_match else 0
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch doctors: {str(e)}"
        )
