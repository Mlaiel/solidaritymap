"""
Tests for Prescription Service
"""
import pytest
from services.prescription_service import PrescriptionService
from uuid import uuid4


@pytest.fixture
def prescription_service():
    """Create prescription service instance"""
    return PrescriptionService()


def test_create_prescription(prescription_service):
    """Test prescription creation"""
    medications = [
        {
            'name': 'Amoxicillin',
            'dosage': '500mg',
            'frequency': '3 times daily',
            'duration': '7 days'
        }
    ]
    
    result = prescription_service.create_prescription(
        patient_id=uuid4(),
        doctor_id=uuid4(),
        medications=medications,
        instructions='Take with food'
    )
    
    assert 'prescription_id' in result
    assert 'qr_code' in result
    assert result['medications'] == medications


def test_detect_drug_interaction(prescription_service):
    """Test detection of drug interactions"""
    medications = [
        {'name': 'warfarin', 'dosage': '5mg', 'frequency': 'once daily', 'duration': '30 days'},
        {'name': 'aspirin', 'dosage': '81mg', 'frequency': 'once daily', 'duration': '30 days'}
    ]
    
    validation = prescription_service.validate_medications(medications)
    
    assert 'warnings' in validation
    assert len(validation['warnings']) > 0
    assert any('INTERACTION' in w for w in validation['warnings'])


def test_detect_allergy(prescription_service):
    """Test detection of patient allergies"""
    medications = [
        {'name': 'penicillin', 'dosage': '500mg', 'frequency': '3 times daily', 'duration': '10 days'}
    ]
    
    validation = prescription_service.validate_medications(
        medications,
        patient_allergies=['penicillin']
    )
    
    assert validation['valid'] is False
    assert validation['critical'] is True
    assert any('ALLERGY' in w for w in validation['warnings'])


def test_qr_code_generation(prescription_service):
    """Test QR code generation for prescription"""
    medications = [
        {'name': 'Ibuprofen', 'dosage': '400mg', 'frequency': 'as needed', 'duration': '14 days'}
    ]
    
    result = prescription_service.create_prescription(
        patient_id=uuid4(),
        doctor_id=uuid4(),
        medications=medications
    )
    
    assert 'qr_code' in result
    assert result['qr_code'].startswith('data:image/png;base64,')


def test_validate_no_interactions(prescription_service):
    """Test validation with no interactions"""
    medications = [
        {'name': 'Ibuprofen', 'dosage': '400mg', 'frequency': 'twice daily', 'duration': '7 days'}
    ]
    
    validation = prescription_service.validate_medications(medications)
    
    assert validation['valid'] is True
    assert len(validation['warnings']) == 0
