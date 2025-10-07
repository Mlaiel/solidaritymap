"""
Doctor Matching Service
Match patients with available doctors based on specialty and availability
"""
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from uuid import UUID


class DoctorMatchingService:
    """Service for matching patients with available doctors"""
    
    def __init__(self):
        # Mock doctor database (in production: query actual database)
        self.mock_doctors = [
            {
                'id': 'doc-001',
                'name': 'Dr. Sarah Johnson',
                'specialty': 'general',
                'languages': ['en', 'fr'],
                'rating': 4.8,
                'availability': 'available',
                'location': 'New York',
                'consultation_fee': 75.0
            },
            {
                'id': 'doc-002',
                'name': 'Dr. Michael Chen',
                'specialty': 'cardiology',
                'languages': ['en', 'zh'],
                'rating': 4.9,
                'availability': 'available',
                'location': 'San Francisco',
                'consultation_fee': 150.0
            },
            {
                'id': 'doc-003',
                'name': 'Dr. Maria Garcia',
                'specialty': 'dermatology',
                'languages': ['en', 'es'],
                'rating': 4.7,
                'availability': 'available',
                'location': 'Miami',
                'consultation_fee': 120.0
            },
            {
                'id': 'doc-004',
                'name': 'Dr. Ahmed Hassan',
                'specialty': 'pediatrics',
                'languages': ['en', 'ar'],
                'rating': 4.9,
                'availability': 'busy',
                'location': 'Chicago',
                'consultation_fee': 100.0
            }
        ]
    
    def find_available_doctor(
        self,
        specialty: str = 'general',
        urgency: str = 'routine',
        language: str = 'en',
        max_distance_km: Optional[float] = None,
        patient_location: Optional[str] = None
    ) -> Optional[Dict[str, Any]]:
        """
        Find best available doctor matching criteria
        
        Args:
            specialty: Medical specialty required
            urgency: Level of urgency (emergency, urgent, routine)
            language: Preferred language
            max_distance_km: Maximum distance for in-person consultations
            patient_location: Patient's location for distance calculation
            
        Returns:
            Matched doctor information or None
        """
        # Filter available doctors
        available_doctors = [
            doc for doc in self.mock_doctors
            if doc['availability'] == 'available' or urgency == 'emergency'
        ]
        
        # Filter by specialty
        if specialty != 'general':
            available_doctors = [
                doc for doc in available_doctors
                if doc['specialty'] == specialty
            ]
        
        # Filter by language
        available_doctors = [
            doc for doc in available_doctors
            if language in doc['languages']
        ]
        
        if not available_doctors:
            # Fallback: find next available doctor
            return self._find_next_available(specialty, language)
        
        # Sort by rating
        available_doctors.sort(key=lambda x: x['rating'], reverse=True)
        
        best_match = available_doctors[0]
        
        # Calculate estimated wait time
        wait_time = self._estimate_wait_time(urgency, best_match['availability'])
        
        return {
            'doctor': best_match,
            'estimated_wait_time_minutes': wait_time,
            'consultation_type': 'video',  # Default to video for telemedicine
            'match_confidence': self._calculate_match_confidence(best_match, specialty, language)
        }
    
    def _estimate_wait_time(self, urgency: str, availability: str) -> int:
        """Estimate wait time in minutes"""
        if urgency == 'emergency':
            return 2  # Emergency: 2 minutes
        elif urgency == 'urgent':
            return 15  # Urgent: 15 minutes
        elif availability == 'available':
            return 5  # Available: 5 minutes
        else:
            return 30  # Busy: 30 minutes
    
    def _calculate_match_confidence(self, doctor: Dict[str, Any], specialty: str, language: str) -> float:
        """Calculate match confidence score"""
        confidence = 0.5  # Base confidence
        
        # Specialty match
        if doctor['specialty'] == specialty or specialty == 'general':
            confidence += 0.2
        
        # Language match
        if language in doctor['languages']:
            confidence += 0.15
        
        # Rating factor
        confidence += (doctor['rating'] / 5.0) * 0.15
        
        return min(confidence, 1.0)
    
    def _find_next_available(self, specialty: str, language: str) -> Optional[Dict[str, Any]]:
        """Find next available doctor with scheduling"""
        # In production: query actual availability schedule
        return {
            'doctor': None,
            'estimated_wait_time_minutes': 60,
            'message': 'No doctors immediately available. We will notify you when a doctor becomes available.',
            'scheduled_time': (datetime.now() + timedelta(hours=1)).isoformat()
        }


class VideoCallService:
    """Service for managing video call consultations"""
    
    def __init__(self, twilio_config: Optional[Dict[str, str]] = None):
        self.twilio_config = twilio_config
        self.active_rooms = {}
    
    def create_room(self, consultation_id: UUID) -> Dict[str, Any]:
        """
        Create WebRTC video call room
        
        In production: Integrate with Twilio Video, Jitsi, or custom WebRTC
        
        Args:
            consultation_id: Unique consultation identifier
            
        Returns:
            Room information with access tokens
        """
        room_id = f"room-{consultation_id}"
        
        # Mock room creation (in production: use actual WebRTC service)
        room_info = {
            'room_id': room_id,
            'consultation_id': str(consultation_id),
            'status': 'created',
            'created_at': datetime.now().isoformat(),
            'access_url': f"https://medcare.iacherie.com/video/{room_id}",
            'patient_token': self._generate_access_token(room_id, 'patient'),
            'doctor_token': self._generate_access_token(room_id, 'doctor'),
            'max_participants': 2,
            'recording_enabled': True,  # For medical records
            'expires_at': (datetime.now() + timedelta(hours=2)).isoformat()
        }
        
        self.active_rooms[room_id] = room_info
        return room_info
    
    def _generate_access_token(self, room_id: str, role: str) -> str:
        """Generate access token for room participant"""
        # In production: Generate actual JWT token with Twilio or custom logic
        token = f"mock_token_{room_id}_{role}_{datetime.now().timestamp()}"
        return token
    
    def join_room(self, room_id: str, participant_id: str, role: str) -> Dict[str, Any]:
        """
        Join existing video call room
        
        Args:
            room_id: Room identifier
            participant_id: Participant identifier
            role: 'patient' or 'doctor'
            
        Returns:
            Join information with access details
        """
        if room_id not in self.active_rooms:
            return {
                'error': 'Room not found',
                'status': 'failed'
            }
        
        room = self.active_rooms[room_id]
        
        return {
            'room_id': room_id,
            'access_url': room['access_url'],
            'access_token': self._generate_access_token(room_id, role),
            'participant_id': participant_id,
            'role': role,
            'status': 'joined'
        }
    
    def end_room(self, room_id: str) -> Dict[str, Any]:
        """
        End video call and cleanup
        
        Args:
            room_id: Room identifier
            
        Returns:
            Completion status
        """
        if room_id in self.active_rooms:
            room = self.active_rooms[room_id]
            room['status'] = 'ended'
            room['ended_at'] = datetime.now().isoformat()
            
            # In production: Save recording, cleanup resources
            
            del self.active_rooms[room_id]
            
            return {
                'room_id': room_id,
                'status': 'ended',
                'message': 'Video call ended successfully'
            }
        
        return {
            'error': 'Room not found',
            'status': 'failed'
        }
