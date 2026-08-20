from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.appointment import Appointment


def has_overlap(
    db: Session,
    doctor_id: int,
    new_start: datetime,
    new_end: datetime,
) -> bool:
    statement = select(Appointment).where(
        Appointment.doctor_id == doctor_id,
        Appointment.appointment_start < new_end,
        Appointment.appointment_end > new_start,
    )
    return db.execute(statement).scalar_one_or_none() is not None
