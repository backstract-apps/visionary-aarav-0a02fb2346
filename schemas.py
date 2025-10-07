from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Providers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None


class ReadProviders(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    class Config:
        from_attributes = True


class Clients(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None


class ReadClients(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None


class ReadServices(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[Any]=None


class ReadAppointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[Any]=None
    class Config:
        from_attributes = True


class Availability(BaseModel):
    provider_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None


class ReadAvailability(BaseModel):
    provider_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProviders(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutProvidersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostClients(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    name: Optional[str]=None
    duration_minutes: Optional[int]=None

    class Config:
        from_attributes = True



class PutServicesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    duration_minutes: Optional[int]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: Optional[int]=None
    client_id: Optional[int]=None
    provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[str]=None

    class Config:
        from_attributes = True



class PostAvailability(BaseModel):
    provider_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True



class PutAvailabilityId(BaseModel):
    id: Optional[int]=None
    provider_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None

    class Config:
        from_attributes = True

