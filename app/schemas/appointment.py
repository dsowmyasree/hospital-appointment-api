from datetime import datetime

from pydantic import BaseModel, ConfigDict, field_validator


class AppointmentBase(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_start: datetime
    appointment_end: datetime

    @field_validator("appointment_end")
    @classmethod
    def end_must_be_after_start(cls, value, info):
        start = info.data.get("appointment_start")
        if start is not None and value <= start:
            raise ValueError("appointment_end must be after appointment_start")
        return value


class AppointmentCreate(AppointmentBase):
    pass


class AppointmentResponse(AppointmentBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
