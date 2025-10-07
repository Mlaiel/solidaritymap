"""
SOS Emergency Routes
API endpoints pour système SOS d'urgence
"""
from fastapi import APIRouter, Depends, HTTPException, status
from uuid import UUID
from typing import Optional

from models.sos_alert import (
    SOSAlert, SOSTriggerRequest, SOSCancelRequest, SOSStatus
)
from services.emergency_dispatcher import SOSService

router = APIRouter(prefix="/guardian/sos", tags=["SOS Emergency"])


# Dependency to get current user (placeholder)
async def get_current_user():
    """Get authenticated user"""
    # TODO: Implement real authentication
    return {"id": UUID("00000000-0000-0000-0000-000000000000"), "name": "Test User"}


# Dependency to get database session (placeholder)
async def get_db():
    """Get database session"""
    # TODO: Implement real database connection
    yield None


@router.post("/trigger", response_model=SOSAlert, status_code=status.HTTP_201_CREATED)
async def trigger_sos(
    sos_data: SOSTriggerRequest,
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """
    Déclencher une alerte SOS
    
    - **location**: Position GPS (optionnel)
    - **trigger_type**: Type de déclenchement (manual, fall_detection, panic_button, auto)
    
    Démarre un countdown (10s par défaut) avant dispatch automatique.
    L'utilisateur peut annuler pendant le countdown.
    """
    service = SOSService(db)
    alert = await service.trigger_sos(
        user_id=current_user["id"],
        request=sos_data
    )
    return alert


@router.put("/{alert_id}/cancel", status_code=status.HTTP_200_OK)
async def cancel_sos(
    alert_id: UUID,
    cancel_data: SOSCancelRequest,
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """
    Annuler une alerte SOS pendant le countdown
    
    - **alert_id**: ID de l'alerte à annuler
    - **reason**: Raison de l'annulation (optionnel)
    """
    service = SOSService(db)
    success = await service.cancel_sos(alert_id, current_user["id"])
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot cancel SOS alert"
        )
    
    return {"message": "SOS alert cancelled successfully"}


@router.get("/status", response_model=Optional[SOSAlert])
async def get_sos_status(
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """
    Obtenir le statut SOS actuel de l'utilisateur
    
    Retourne l'alerte SOS active (en countdown ou dispatched)
    ou None si aucune alerte active.
    
    Utilisé par l'UI pour afficher le countdown.
    """
    service = SOSService(db)
    alert = await service.get_sos_status(current_user["id"])
    return alert


@router.put("/{alert_id}/resolve", response_model=SOSAlert)
async def resolve_sos(
    alert_id: UUID,
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """
    Marquer une alerte SOS comme résolue
    
    - **alert_id**: ID de l'alerte
    
    Envoie une notification de confirmation aux contacts d'urgence.
    """
    service = SOSService(db)
    alert = await service.resolve_sos(alert_id, current_user["id"])
    
    if not alert:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="SOS alert not found"
        )
    
    return alert


@router.get("/history", response_model=list[SOSAlert])
async def get_sos_history(
    limit: int = 20,
    offset: int = 0,
    current_user: dict = Depends(get_current_user),
    db = Depends(get_db)
):
    """
    Obtenir l'historique des alertes SOS
    
    - **limit**: Nombre maximum de résultats (défaut: 20)
    - **offset**: Décalage pour pagination (défaut: 0)
    
    Retourne les alertes SOS passées de l'utilisateur.
    """
    service = SOSService(db)
    alerts = await service.get_sos_history(
        user_id=current_user["id"],
        limit=limit,
        offset=offset
    )
    return alerts
