from collections.abc import Iterable

from sqlalchemy import select
from sqlalchemy.orm import Session

from api import schemas
from db import models


def create_incident(db: Session, data: schemas.IncidentCreate) -> models.Incident:
    try:
        incident = models.Incident(description=data.description, status=data.status, source=data.source)
        db.add(incident)
        db.commit()
        db.refresh(incident)
    except Exception as e:
        db.rollback()
        raise e
    return incident


def list_incidents(db: Session, status: models.IncidentStatus | None = None) -> Iterable[models.Incident]:
    try:
        stmt = select(models.Incident).order_by(models.Incident.created_at.desc())
        if status:
            stmt = stmt.where(models.Incident.status == status)
    except Exception as e:
        db.rollback()
        raise e
    return db.execute(stmt).scalars().all()


def update_incident_status(db: Session, incident_id: int, status: models.IncidentStatus) -> models.Incident | None:
    try:
        obj = db.get(models.Incident, incident_id)
        if not obj:
            return None
        obj.status = status
        db.add(obj)
        db.commit()
        db.refresh(obj)
    except Exception as e:
        db.rollback()
        raise e
    return obj
