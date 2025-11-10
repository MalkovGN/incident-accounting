
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from api.schemas import IncidentCreate, IncidentOut, IncidentUpdateStatus
from db import models
from db.get_db import get_db
from db.incedents import crud

router = APIRouter(prefix="/api/v1/incidents", tags=["incidents"])

@router.post("", response_model=IncidentOut, status_code=status.HTTP_201_CREATED)
def create_incident(
        payload: IncidentCreate,
        db: Session = Depends(get_db)
):
    return crud.create_incident(db, payload)

@router.get("", response_model=list[IncidentOut])
def list_incidents(
        status_filter: models.IncidentStatus | None = Query(None, alias="status"),
        db: Session = Depends(get_db)
):
    return crud.list_incidents(db, status=status_filter)

@router.patch("/{incident_id}", response_model=IncidentOut)
def patch_incident_status(incident_id: int, payload: IncidentUpdateStatus, db: Session = Depends(get_db)):
    updated = crud.update_incident_status(db, incident_id, payload.status)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incident not found")
    return updated
