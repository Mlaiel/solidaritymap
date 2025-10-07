"""
Prescription Service
Electronic prescription management with QR codes
"""
from typing import List, Dict, Any, Optional
import qrcode
from io import BytesIO
import base64
import json
from datetime import date, datetime
from uuid import UUID


class PrescriptionService:
    """Service for creating and managing electronic prescriptions"""
    
    def __init__(self):
        self.drug_interactions = {
            'warfarin': ['aspirin', 'ibuprofen', 'naproxen'],
            'aspirin': ['warfarin', 'clopidogrel'],
            'ibuprofen': ['warfarin', 'aspirin'],
            'metformin': ['alcohol'],
            'lisinopril': ['potassium supplements'],
        }
        
        self.common_allergies = ['penicillin', 'sulfa', 'aspirin', 'ibuprofen']
    
    def create_prescription(
        self, 
        patient_id: UUID,
        doctor_id: UUID,
        medications: List[Dict[str, Any]],
        instructions: Optional[str] = None,
        consultation_id: Optional[UUID] = None
    ) -> Dict[str, Any]:
        """
        Create electronic prescription with validation
        
        Args:
            patient_id: Patient UUID
            doctor_id: Prescribing doctor UUID
            medications: List of medication items
            instructions: Special instructions
            consultation_id: Optional linked consultation
            
        Returns:
            Prescription data with QR code
        """
        # Validate medications (check interactions, allergies, etc.)
        validation_result = self.validate_medications(medications)
        
        if not validation_result['valid']:
            return {
                'error': 'Medication validation failed',
                'warnings': validation_result['warnings']
            }
        
        # Generate prescription ID
        prescription_id = str(UUID)
        
        # Generate QR code
        qr_code_data = {
            'prescription_id': prescription_id,
            'patient_id': str(patient_id),
            'doctor_id': str(doctor_id),
            'medications': medications,
            'timestamp': datetime.now().isoformat()
        }
        
        qr_code = self._generate_qr_code(qr_code_data)
        
        return {
            'prescription_id': prescription_id,
            'patient_id': patient_id,
            'doctor_id': doctor_id,
            'medications': medications,
            'instructions': instructions,
            'qr_code': qr_code,
            'validation_warnings': validation_result.get('warnings', []),
            'created_at': datetime.now().isoformat()
        }
    
    def validate_medications(
        self, 
        medications: List[Dict[str, Any]], 
        patient_allergies: List[str] = None,
        current_medications: List[str] = None
    ) -> Dict[str, Any]:
        """
        Validate medication list for interactions and contraindications
        
        Args:
            medications: List of prescribed medications
            patient_allergies: Known patient allergies
            current_medications: Current patient medications
            
        Returns:
            Validation result with warnings
        """
        warnings = []
        patient_allergies = patient_allergies or []
        current_medications = current_medications or []
        
        med_names = [med['name'].lower() for med in medications]
        
        # Check for allergies
        for med in medications:
            med_name = med['name'].lower()
            for allergy in patient_allergies:
                if allergy.lower() in med_name:
                    warnings.append(f"⚠️ ALLERGY WARNING: Patient allergic to {allergy}")
        
        # Check for drug interactions
        for i, med1 in enumerate(med_names):
            # Check interactions with prescribed meds
            for med2 in med_names[i+1:]:
                if self._has_interaction(med1, med2):
                    warnings.append(f"⚠️ INTERACTION: {med1} may interact with {med2}")
            
            # Check interactions with current medications
            for current_med in current_medications:
                if self._has_interaction(med1, current_med.lower()):
                    warnings.append(f"⚠️ INTERACTION: {med1} may interact with current medication {current_med}")
        
        # Determine if prescription is valid
        critical_warnings = [w for w in warnings if 'ALLERGY' in w]
        
        return {
            'valid': len(critical_warnings) == 0,
            'warnings': warnings,
            'critical': len(critical_warnings) > 0
        }
    
    def _has_interaction(self, drug1: str, drug2: str) -> bool:
        """Check if two drugs have known interactions"""
        if drug1 in self.drug_interactions:
            if drug2 in self.drug_interactions[drug1]:
                return True
        if drug2 in self.drug_interactions:
            if drug1 in self.drug_interactions[drug2]:
                return True
        return False
    
    def _generate_qr_code(self, data: Dict[str, Any]) -> str:
        """
        Generate QR code for prescription verification
        
        Args:
            data: Prescription data to encode
            
        Returns:
            Base64-encoded QR code image
        """
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        
        # Convert data to JSON string
        json_data = json.dumps(data)
        qr.add_data(json_data)
        qr.make(fit=True)
        
        # Create image
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Convert to base64
        buffered = BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        
        return f"data:image/png;base64,{img_str}"
    
    def verify_prescription_qr(self, qr_data: str) -> Dict[str, Any]:
        """
        Verify prescription from QR code (for pharmacy use)
        
        Args:
            qr_data: JSON string from QR code
            
        Returns:
            Verification result
        """
        try:
            data = json.loads(qr_data)
            
            # In production: Query database to verify
            # prescription_id = data.get('prescription_id')
            # db_prescription = get_prescription_from_db(prescription_id)
            
            return {
                'valid': True,
                'prescription_id': data.get('prescription_id'),
                'patient_id': data.get('patient_id'),
                'medications': data.get('medications'),
                'timestamp': data.get('timestamp'),
                'message': 'Prescription verified successfully'
            }
        except Exception as e:
            return {
                'valid': False,
                'error': f"Verification failed: {str(e)}"
            }
    
    def generate_prescription_pdf(self, prescription_data: Dict[str, Any]) -> bytes:
        """
        Generate PDF version of prescription
        
        In production: Use ReportLab to create professional PDF
        
        Args:
            prescription_data: Complete prescription information
            
        Returns:
            PDF bytes
        """
        # Mock implementation
        # In production: Use reportlab to generate actual PDF
        pdf_content = f"""
        ELECTRONIC PRESCRIPTION
        
        Prescription ID: {prescription_data.get('prescription_id')}
        Date: {prescription_data.get('created_at')}
        
        Patient ID: {prescription_data.get('patient_id')}
        Doctor ID: {prescription_data.get('doctor_id')}
        
        MEDICATIONS:
        {self._format_medications(prescription_data.get('medications', []))}
        
        INSTRUCTIONS:
        {prescription_data.get('instructions', 'No special instructions')}
        
        QR Code: [QR code would be embedded here]
        
        This is an electronic prescription. Verify authenticity using QR code.
        """
        
        return pdf_content.encode('utf-8')
    
    def _format_medications(self, medications: List[Dict[str, Any]]) -> str:
        """Format medication list for display"""
        formatted = []
        for i, med in enumerate(medications, 1):
            formatted.append(
                f"{i}. {med['name']} - {med['dosage']}\n"
                f"   Frequency: {med['frequency']}\n"
                f"   Duration: {med['duration']}\n"
            )
        return '\n'.join(formatted)
