"""WebSocket service for real-time notifications"""

from typing import Dict, Set, List
from fastapi import WebSocket
import json
import logging

logger = logging.getLogger(__name__)


class WebSocketManager:
    """Manage WebSocket connections for real-time notifications"""
    
    def __init__(self):
        # Store active connections: {user_id: Set[WebSocket]}
        self.active_connections: Dict[str, Set[WebSocket]] = {}
        # Store connection metadata
        self.connection_metadata: Dict[WebSocket, Dict] = {}
    
    async def connect(self, websocket: WebSocket, user_id: str, metadata: Dict = None):
        """
        Accept and register a new WebSocket connection
        
        Args:
            websocket: WebSocket connection
            user_id: User ID
            metadata: Optional connection metadata (device, location, etc.)
        """
        await websocket.accept()
        
        if user_id not in self.active_connections:
            self.active_connections[user_id] = set()
        
        self.active_connections[user_id].add(websocket)
        self.connection_metadata[websocket] = metadata or {}
        
        logger.info(f"WebSocket connected for user {user_id}")
    
    def disconnect(self, websocket: WebSocket, user_id: str):
        """
        Remove a WebSocket connection
        
        Args:
            websocket: WebSocket connection to remove
            user_id: User ID
        """
        if user_id in self.active_connections:
            self.active_connections[user_id].discard(websocket)
            
            if not self.active_connections[user_id]:
                del self.active_connections[user_id]
        
        if websocket in self.connection_metadata:
            del self.connection_metadata[websocket]
        
        logger.info(f"WebSocket disconnected for user {user_id}")
    
    async def send_personal_message(self, message: str, user_id: str):
        """
        Send message to all connections of a specific user
        
        Args:
            message: Message to send
            user_id: Target user ID
        """
        if user_id not in self.active_connections:
            logger.warning(f"No active connections for user {user_id}")
            return
        
        disconnected = set()
        
        for connection in self.active_connections[user_id]:
            try:
                await connection.send_text(message)
            except Exception as e:
                logger.error(f"Error sending message to user {user_id}: {e}")
                disconnected.add(connection)
        
        # Clean up disconnected sockets
        for connection in disconnected:
            self.disconnect(connection, user_id)
    
    async def send_json_message(self, data: Dict, user_id: str):
        """
        Send JSON message to a specific user
        
        Args:
            data: Data dictionary to send as JSON
            user_id: Target user ID
        """
        message = json.dumps(data)
        await self.send_personal_message(message, user_id)
    
    async def broadcast(self, message: str):
        """
        Broadcast message to all connected users
        
        Args:
            message: Message to broadcast
        """
        disconnected = []
        
        for user_id, connections in self.active_connections.items():
            for connection in connections:
                try:
                    await connection.send_text(message)
                except Exception as e:
                    logger.error(f"Error broadcasting to user {user_id}: {e}")
                    disconnected.append((connection, user_id))
        
        # Clean up disconnected sockets
        for connection, user_id in disconnected:
            self.disconnect(connection, user_id)
    
    async def broadcast_to_module(self, message: str, module: str):
        """
        Broadcast message to all users in a specific module
        
        Args:
            message: Message to send
            module: Module name (ia2good, guardian, etc.)
        """
        for user_id, connections in self.active_connections.items():
            for connection in connections:
                metadata = self.connection_metadata.get(connection, {})
                if metadata.get("module") == module:
                    try:
                        await connection.send_text(message)
                    except Exception as e:
                        logger.error(f"Error sending to user {user_id}: {e}")
    
    def get_active_users(self) -> List[str]:
        """
        Get list of currently connected user IDs
        
        Returns:
            List of user IDs
        """
        return list(self.active_connections.keys())
    
    def get_connection_count(self, user_id: str = None) -> int:
        """
        Get number of active connections
        
        Args:
            user_id: Optional user ID to get count for specific user
            
        Returns:
            Number of connections
        """
        if user_id:
            return len(self.active_connections.get(user_id, set()))
        
        return sum(len(connections) for connections in self.active_connections.values())


# Global WebSocket manager instance
ws_manager = WebSocketManager()
