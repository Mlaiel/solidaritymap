"""
SOS Emergency Service
Gère les alertes SOS d'urgence avec countdown et dispatch
"""
from datetime import datetime
from uuid import UUID
from typing import Optional, List
import logging

from models.sos_alert import (
    SOSAlert, SOSTriggerRequest, TriggerType, SOSStatus, GeoPoint
)

logger = logging.getLogger(__name__)


class SOSService:
    """Service de gestion des alertes SOS"""
    
    def __init__(self, db_session):
        self.db = db_session
        
    async def trigger_sos(
        self,
        user_id: UUID,
        request: SOSTriggerRequest
    ) -> SOSAlert:
        """
        Déclencher une alerte SOS
        
        Logique:
        1. Créer alerte (status=countdown)
        2. Démarrer countdown (10s default)
        3. Afficher UI countdown (annulable)
        4. Si timeout → dispatch automatique
        5. Récupérer contacts d'urgence
        6. Envoyer SMS + push à tous contacts
        7. Envoyer localisation GPS
        8. Option: appel auto 112
        9. Update status=dispatched
        10. Log alerte
        """
        logger.info(f"SOS triggered for user {user_id}")
        
        # Get user profile for countdown setting
        countdown = await self._get_user_countdown(user_id)
        
        # Create SOS alert
        alert = SOSAlert(
            user_id=user_id,
            location=request.location,
            trigger_type=request.trigger_type,
            status=SOSStatus.COUNTDOWN,
            countdown_seconds=countdown,
            created_at=datetime.utcnow()
        )
        
        # TODO: Save to database
        # TODO: Start countdown timer (use background task or Celery)
        # TODO: Schedule auto-dispatch after countdown
        
        logger.info(f"SOS alert created: {alert.id} with {countdown}s countdown")
        return alert
    
    async def cancel_sos(self, alert_id: UUID, user_id: UUID) -> bool:
        """
        Annuler une alerte SOS pendant le countdown
        
        Returns:
            True si annulation réussie, False sinon
        """
        logger.info(f"Attempting to cancel SOS alert {alert_id}")
        
        # TODO: Fetch alert from database
        # TODO: Check if alert belongs to user
        # TODO: Check if alert is still in countdown status
        # TODO: Update status to CANCELLED
        # TODO: Cancel scheduled dispatch task
        
        logger.info(f"SOS alert {alert_id} cancelled")
        return True
    
    async def dispatch_sos(self, alert_id: UUID) -> dict:
        """
        Dispatcher une alerte SOS vers les contacts d'urgence
        
        Message SMS template:
        🆘 ALERTE URGENCE Guardian
        {user_name} a déclenché une alerte SOS
        📍 Localisation: {google_maps_link}
        ⏰ Heure: {timestamp}
        📞 Contactez immédiatement
        
        Returns:
            Dict avec résultats de dispatch (contacts notifiés, erreurs, etc.)
        """
        logger.info(f"Dispatching SOS alert {alert_id}")
        
        # TODO: Fetch alert from database
        # TODO: Get user info and emergency contacts
        # TODO: Generate Google Maps link from location
        # TODO: Send SMS to all contacts (via Twilio)
        # TODO: Send push notifications
        # TODO: Optionally call 112 if enabled
        # TODO: Update alert status to DISPATCHED
        # TODO: Log contacts notified
        
        result = {
            "alert_id": alert_id,
            "dispatched_at": datetime.utcnow(),
            "contacts_notified": [],
            "errors": []
        }
        
        logger.info(f"SOS alert {alert_id} dispatched to {len(result['contacts_notified'])} contacts")
        return result
    
    async def resolve_sos(self, alert_id: UUID, user_id: UUID) -> SOSAlert:
        """
        Marquer une alerte SOS comme résolue
        """
        logger.info(f"Resolving SOS alert {alert_id}")
        
        # TODO: Fetch alert from database
        # TODO: Update status to RESOLVED
        # TODO: Calculate response time
        # TODO: Send confirmation to user and contacts
        
        return None
    
    async def get_sos_status(self, user_id: UUID) -> Optional[SOSAlert]:
        """
        Obtenir le statut SOS actuel de l'utilisateur
        Pour affichage dans l'UI
        """
        # TODO: Query database for active SOS alert
        return None
    
    async def get_sos_history(
        self,
        user_id: UUID,
        limit: int = 20,
        offset: int = 0
    ) -> List[SOSAlert]:
        """
        Obtenir l'historique des alertes SOS
        """
        # TODO: Query database for user's SOS history
        return []
    
    async def _get_user_countdown(self, user_id: UUID) -> int:
        """Récupérer le countdown configuré pour l'utilisateur"""
        # TODO: Query user's accessibility profile
        return 10  # Default
    
    async def _send_sms(self, phone: str, message: str) -> bool:
        """Envoyer un SMS via Twilio"""
        # TODO: Implement Twilio SMS sending
        logger.info(f"SMS sent to {phone}")
        return True
    
    async def _generate_maps_link(self, location: GeoPoint) -> str:
        """Générer un lien Google Maps"""
        if not location:
            return ""
        return f"https://maps.google.com/?q={location.latitude},{location.longitude}"
