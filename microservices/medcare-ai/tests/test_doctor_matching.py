"""
Tests for Doctor Matching and Video Call Services
"""
import pytest
from services.doctor_matching import DoctorMatchingService, VideoCallService
from uuid import uuid4


@pytest.fixture
def doctor_matcher():
    """Create doctor matching service instance"""
    return DoctorMatchingService()


@pytest.fixture
def video_service():
    """Create video call service instance"""
    return VideoCallService()


def test_find_available_doctor_general(doctor_matcher):
    """Test finding available general practitioner"""
    result = doctor_matcher.find_available_doctor(
        specialty='general',
        urgency='routine',
        language='en'
    )
    
    assert result is not None
    assert 'doctor' in result
    assert result['doctor'] is not None
    assert 'estimated_wait_time_minutes' in result


def test_find_specialist(doctor_matcher):
    """Test finding specialist doctor"""
    result = doctor_matcher.find_available_doctor(
        specialty='cardiology',
        urgency='urgent',
        language='en'
    )
    
    assert result is not None
    if result.get('doctor'):
        assert result['doctor']['specialty'] == 'cardiology'


def test_emergency_matching(doctor_matcher):
    """Test emergency doctor matching (should be fast)"""
    result = doctor_matcher.find_available_doctor(
        specialty='general',
        urgency='emergency',
        language='en'
    )
    
    assert result is not None
    assert result['estimated_wait_time_minutes'] <= 5


def test_create_video_room(video_service):
    """Test WebRTC room creation"""
    consultation_id = uuid4()
    
    room = video_service.create_room(consultation_id)
    
    assert 'room_id' in room
    assert 'patient_token' in room
    assert 'doctor_token' in room
    assert room['status'] == 'created'


def test_join_video_room(video_service):
    """Test joining video consultation"""
    consultation_id = uuid4()
    
    # Create room first
    room = video_service.create_room(consultation_id)
    room_id = room['room_id']
    
    # Join as patient
    join_result = video_service.join_room(room_id, 'patient-123', 'patient')
    
    assert join_result['status'] == 'joined'
    assert 'access_token' in join_result


def test_end_video_room(video_service):
    """Test ending video consultation"""
    consultation_id = uuid4()
    
    # Create room
    room = video_service.create_room(consultation_id)
    room_id = room['room_id']
    
    # End room
    result = video_service.end_room(room_id)
    
    assert result['status'] == 'ended'
    assert room_id not in video_service.active_rooms


def test_join_nonexistent_room(video_service):
    """Test joining non-existent room"""
    result = video_service.join_room('fake-room-id', 'patient-123', 'patient')
    
    assert 'error' in result
    assert result['status'] == 'failed'
