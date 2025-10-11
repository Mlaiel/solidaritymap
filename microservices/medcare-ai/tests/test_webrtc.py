"""
Tests for WebRTC Signaling Service
"""
import pytest
import asyncio
from unittest.mock import Mock, AsyncMock, patch
from services.signaling_service import SignalingService, get_signaling_service


class TestSignalingService:
    """Test WebRTC signaling service"""
    
    @pytest.fixture
    def service(self):
        """Create fresh signaling service for each test"""
        return SignalingService()
    
    def test_create_room(self, service):
        """Test room creation"""
        consultation_id = "test-consultation-123"
        result = service.create_room(consultation_id)
        
        assert 'error' not in result
        assert result['room_id'] == consultation_id
        assert result['status'] == 'ready'
        assert 'ice_servers' in result
        assert len(result['ice_servers']) > 0
        
        # Verify ICE servers include STUN and TURN
        ice_servers = result['ice_servers']
        stun_servers = [s for s in ice_servers if 'stun:' in s['urls']]
        turn_servers = [s for s in ice_servers if 'turn:' in s['urls']]
        
        assert len(stun_servers) > 0, "Should have STUN servers"
        assert len(turn_servers) > 0, "Should have TURN servers"
    
    def test_create_duplicate_room(self, service):
        """Test creating duplicate room returns error"""
        consultation_id = "test-consultation-123"
        
        # Create first room
        result1 = service.create_room(consultation_id)
        assert 'error' not in result1
        
        # Try to create duplicate
        result2 = service.create_room(consultation_id)
        assert 'error' in result2
    
    @pytest.mark.asyncio
    async def test_join_room(self, service):
        """Test joining a room"""
        consultation_id = "test-consultation-123"
        service.create_room(consultation_id)
        
        # Create mock websocket
        ws = AsyncMock()
        
        # Patient joins
        result = await service.join_room(
            consultation_id,
            "patient-123",
            "patient",
            ws
        )
        
        assert result['status'] == 'joined'
        assert result['room'] == consultation_id
        assert result['role'] == 'patient'
        assert result['participants_count'] == 1
        assert 'ice_servers' in result
    
    @pytest.mark.asyncio
    async def test_both_participants_join(self, service):
        """Test both participants joining activates room"""
        consultation_id = "test-consultation-123"
        service.create_room(consultation_id)
        
        ws1 = AsyncMock()
        ws2 = AsyncMock()
        
        # Patient joins
        await service.join_room(consultation_id, "patient-123", "patient", ws1)
        
        # Doctor joins
        result = await service.join_room(consultation_id, "doctor-456", "doctor", ws2)
        
        assert result['participants_count'] == 2
        
        # Check room status
        status = service.get_room_status(consultation_id)
        assert status['status'] == 'active'
    
    @pytest.mark.asyncio
    async def test_handle_offer(self, service):
        """Test handling WebRTC offer"""
        consultation_id = "test-consultation-123"
        service.create_room(consultation_id)
        
        ws1 = AsyncMock()
        ws2 = AsyncMock()
        
        # Both join
        await service.join_room(consultation_id, "patient-123", "patient", ws1)
        await service.join_room(consultation_id, "doctor-456", "doctor", ws2)
        
        # Patient sends offer
        offer_sdp = "v=0\r\no=- 123456 2 IN IP4 127.0.0.1\r\n..."
        result = await service.handle_offer(
            consultation_id,
            "patient-123",
            offer_sdp
        )
        
        assert result['status'] == 'offer_sent'
        
        # Verify offer was stored
        assert consultation_id in service.signaling_data
        assert 'offer' in service.signaling_data[consultation_id]
        assert service.signaling_data[consultation_id]['offer']['sdp'] == offer_sdp
        
        # Verify doctor was notified
        ws2.send_json.assert_called_once()
        call_args = ws2.send_json.call_args[0][0]
        assert call_args['type'] == 'offer'
        assert call_args['sdp'] == offer_sdp
    
    @pytest.mark.asyncio
    async def test_handle_answer(self, service):
        """Test handling WebRTC answer"""
        consultation_id = "test-consultation-123"
        service.create_room(consultation_id)
        
        ws1 = AsyncMock()
        ws2 = AsyncMock()
        
        await service.join_room(consultation_id, "patient-123", "patient", ws1)
        await service.join_room(consultation_id, "doctor-456", "doctor", ws2)
        
        # Doctor sends answer
        answer_sdp = "v=0\r\no=- 789012 2 IN IP4 127.0.0.1\r\n..."
        result = await service.handle_answer(
            consultation_id,
            "doctor-456",
            answer_sdp
        )
        
        assert result['status'] == 'answer_sent'
        
        # Verify answer was stored
        assert 'answer' in service.signaling_data[consultation_id]
        assert service.signaling_data[consultation_id]['answer']['sdp'] == answer_sdp
        
        # Verify patient was notified
        ws1.send_json.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_handle_ice_candidate(self, service):
        """Test handling ICE candidates"""
        consultation_id = "test-consultation-123"
        service.create_room(consultation_id)
        
        ws1 = AsyncMock()
        ws2 = AsyncMock()
        
        await service.join_room(consultation_id, "patient-123", "patient", ws1)
        await service.join_room(consultation_id, "doctor-456", "doctor", ws2)
        
        # Patient sends ICE candidate
        candidate = {
            'candidate': 'candidate:1 1 UDP 2122260223 192.168.1.100 54321 typ host',
            'sdpMLineIndex': 0,
            'sdpMid': 'video'
        }
        
        result = await service.handle_ice_candidate(
            consultation_id,
            "patient-123",
            candidate
        )
        
        assert result['status'] == 'candidate_forwarded'
        
        # Verify candidate was stored
        assert "patient-123" in service.ice_candidates[consultation_id]
        assert len(service.ice_candidates[consultation_id]["patient-123"]) == 1
        
        # Verify doctor was notified
        ws2.send_json.assert_called_once()
        call_args = ws2.send_json.call_args[0][0]
        assert call_args['type'] == 'ice-candidate'
    
    @pytest.mark.asyncio
    async def test_leave_room(self, service):
        """Test leaving a room"""
        consultation_id = "test-consultation-123"
        service.create_room(consultation_id)
        
        ws1 = AsyncMock()
        ws2 = AsyncMock()
        
        await service.join_room(consultation_id, "patient-123", "patient", ws1)
        await service.join_room(consultation_id, "doctor-456", "doctor", ws2)
        
        # Patient leaves
        result = await service.leave_room(consultation_id, "patient-123")
        
        assert result['status'] == 'left'
        
        # Verify doctor was notified
        ws2.send_json.assert_called()
        
        # Check room still exists with 1 participant
        status = service.get_room_status(consultation_id)
        assert len(status['participants']) == 1
    
    @pytest.mark.asyncio
    async def test_cleanup_empty_room(self, service):
        """Test room cleanup when empty"""
        consultation_id = "test-consultation-123"
        service.create_room(consultation_id)
        
        ws = AsyncMock()
        await service.join_room(consultation_id, "patient-123", "patient", ws)
        
        # Patient leaves (last one)
        await service.leave_room(consultation_id, "patient-123")
        
        # Room should be cleaned up
        assert consultation_id not in service.rooms
        assert consultation_id not in service.signaling_data
        assert consultation_id not in service.ice_candidates
    
    def test_get_room_status(self, service):
        """Test getting room status"""
        consultation_id = "test-consultation-123"
        service.create_room(consultation_id)
        
        status = service.get_room_status(consultation_id)
        
        assert status['room_id'] == consultation_id
        assert status['status'] == 'waiting'
        assert 'participants' in status
        assert 'created_at' in status
    
    def test_get_room_status_not_found(self, service):
        """Test getting status of non-existent room"""
        result = service.get_room_status("nonexistent")
        assert 'error' in result
    
    def test_get_active_rooms_stats(self, service):
        """Test getting statistics"""
        # Create some rooms
        service.create_room("room1")
        service.create_room("room2")
        service.create_room("room3")
        
        stats = service.get_active_rooms()
        
        assert stats['total_rooms'] == 3
        assert stats['waiting_rooms'] == 3
        assert stats['active_rooms'] == 0
    
    def test_ice_servers_configuration(self, service):
        """Test ICE servers have correct format"""
        ice_servers = service._get_ice_servers()
        
        # Check each server has required fields
        for server in ice_servers:
            assert 'urls' in server
            
            # TURN servers should have credentials
            if 'turn:' in server['urls']:
                assert 'username' in server
                assert 'credential' in server
    
    def test_singleton_service(self):
        """Test global service instance"""
        service1 = get_signaling_service()
        service2 = get_signaling_service()
        
        assert service1 is service2, "Should return same instance"
    
    @pytest.mark.asyncio
    async def test_multiple_ice_candidates(self, service):
        """Test handling multiple ICE candidates from same peer"""
        consultation_id = "test-consultation-123"
        service.create_room(consultation_id)
        
        ws1 = AsyncMock()
        ws2 = AsyncMock()
        
        await service.join_room(consultation_id, "patient-123", "patient", ws1)
        await service.join_room(consultation_id, "doctor-456", "doctor", ws2)
        
        # Send multiple candidates
        candidates = [
            {'candidate': f'candidate:{i} 1 UDP 2122260223 192.168.1.100 {54320+i} typ host'}
            for i in range(5)
        ]
        
        for candidate in candidates:
            await service.handle_ice_candidate(
                consultation_id,
                "patient-123",
                candidate
            )
        
        # Verify all candidates were stored
        stored = service.ice_candidates[consultation_id]["patient-123"]
        assert len(stored) == 5


class TestWebRTCIntegration:
    """Integration tests for WebRTC flow"""
    
    @pytest.mark.asyncio
    async def test_complete_signaling_flow(self):
        """Test complete WebRTC signaling flow"""
        service = SignalingService()
        consultation_id = "integration-test-123"
        
        # 1. Create room
        room_result = service.create_room(consultation_id)
        assert 'ice_servers' in room_result
        
        # 2. Both participants join
        ws_patient = AsyncMock()
        ws_doctor = AsyncMock()
        
        await service.join_room(consultation_id, "patient-123", "patient", ws_patient)
        await service.join_room(consultation_id, "doctor-456", "doctor", ws_doctor)
        
        # 3. Patient creates and sends offer
        offer_sdp = "v=0\r\no=patient 123 2 IN IP4 0.0.0.0\r\n..."
        await service.handle_offer(consultation_id, "patient-123", offer_sdp)
        
        # 4. Doctor receives offer and sends answer
        answer_sdp = "v=0\r\no=doctor 456 2 IN IP4 0.0.0.0\r\n..."
        await service.handle_answer(consultation_id, "doctor-456", answer_sdp)
        
        # 5. Exchange ICE candidates
        patient_candidate = {'candidate': 'candidate:1 ...', 'sdpMLineIndex': 0}
        doctor_candidate = {'candidate': 'candidate:2 ...', 'sdpMLineIndex': 0}
        
        await service.handle_ice_candidate(consultation_id, "patient-123", patient_candidate)
        await service.handle_ice_candidate(consultation_id, "doctor-456", doctor_candidate)
        
        # 6. Verify signaling data
        signaling_data = service.signaling_data[consultation_id]
        assert 'offer' in signaling_data
        assert 'answer' in signaling_data
        
        # 7. Verify ICE candidates
        assert len(service.ice_candidates[consultation_id]["patient-123"]) == 1
        assert len(service.ice_candidates[consultation_id]["doctor-456"]) == 1
        
        # 8. Patient leaves
        await service.leave_room(consultation_id, "patient-123")
        
        # Verify doctor was notified
        assert ws_doctor.send_json.call_count > 0
        
        # 9. Doctor leaves (room should be cleaned up)
        await service.leave_room(consultation_id, "doctor-456")
        
        assert consultation_id not in service.rooms


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
