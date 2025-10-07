from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_providers(db: Session):

    query = db.query(models.Providers)

    providers_all = query.all()
    providers_all = (
        [new_data.to_dict() for new_data in providers_all]
        if providers_all
        else providers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_all": providers_all},
    }
    return res


async def get_providers_id(db: Session, id: int):

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.id == id))

    providers_one = query.first()

    providers_one = (
        (
            providers_one.to_dict()
            if hasattr(providers_one, "to_dict")
            else vars(providers_one)
        )
        if providers_one
        else providers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_one": providers_one},
    }
    return res


async def post_providers(db: Session, raw_data: schemas.PostProviders):
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info

    record_to_be_added = {"name": name, "contact_info": contact_info}
    new_providers = models.Providers(**record_to_be_added)
    db.add(new_providers)
    db.commit()
    db.refresh(new_providers)
    providers_inserted_record = new_providers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_inserted_record": providers_inserted_record},
    }
    return res


async def put_providers_id(db: Session, raw_data: schemas.PutProvidersId):
    id: int = raw_data.id
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.id == id))
    providers_edited_record = query.first()

    if providers_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "contact_info": contact_info,
        }.items():
            setattr(providers_edited_record, key, value)

        db.commit()
        db.refresh(providers_edited_record)

        providers_edited_record = (
            providers_edited_record.to_dict()
            if hasattr(providers_edited_record, "to_dict")
            else vars(providers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_edited_record": providers_edited_record},
    }
    return res


async def delete_providers_id(db: Session, id: int):

    query = db.query(models.Providers)
    query = query.filter(and_(models.Providers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        providers_deleted = record_to_delete.to_dict()
    else:
        providers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"providers_deleted": providers_deleted},
    }
    return res


async def get_clients(db: Session):

    query = db.query(models.Clients)

    clients_all = query.all()
    clients_all = (
        [new_data.to_dict() for new_data in clients_all] if clients_all else clients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_all": clients_all},
    }
    return res


async def get_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    clients_one = query.first()

    clients_one = (
        (
            clients_one.to_dict()
            if hasattr(clients_one, "to_dict")
            else vars(clients_one)
        )
        if clients_one
        else clients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_one": clients_one},
    }
    return res


async def post_clients(db: Session, raw_data: schemas.PostClients):
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details

    record_to_be_added = {"name": name, "contact_details": contact_details}
    new_clients = models.Clients(**record_to_be_added)
    db.add(new_clients)
    db.commit()
    db.refresh(new_clients)
    clients_inserted_record = new_clients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_inserted_record": clients_inserted_record},
    }
    return res


async def put_clients_id(db: Session, raw_data: schemas.PutClientsId):
    id: int = raw_data.id
    name: str = raw_data.name
    contact_details: str = raw_data.contact_details

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))
    clients_edited_record = query.first()

    if clients_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "contact_details": contact_details,
        }.items():
            setattr(clients_edited_record, key, value)

        db.commit()
        db.refresh(clients_edited_record)

        clients_edited_record = (
            clients_edited_record.to_dict()
            if hasattr(clients_edited_record, "to_dict")
            else vars(clients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_edited_record": clients_edited_record},
    }
    return res


async def delete_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clients_deleted = record_to_delete.to_dict()
    else:
        clients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_deleted": clients_deleted},
    }
    return res


async def get_services(db: Session):

    query = db.query(models.Services)

    services_all = query.all()
    services_all = (
        [new_data.to_dict() for new_data in services_all]
        if services_all
        else services_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_all": services_all},
    }
    return res


async def get_services_id(db: Session, id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.id == id))

    services_one = query.first()

    services_one = (
        (
            services_one.to_dict()
            if hasattr(services_one, "to_dict")
            else vars(services_one)
        )
        if services_one
        else services_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_one": services_one},
    }
    return res


async def delete_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_deleted": appointments_deleted},
    }
    return res


async def post_services(db: Session, raw_data: schemas.PostServices):
    name: str = raw_data.name
    duration_minutes: int = raw_data.duration_minutes

    record_to_be_added = {"name": name, "duration_minutes": duration_minutes}
    new_services = models.Services(**record_to_be_added)
    db.add(new_services)
    db.commit()
    db.refresh(new_services)
    services_inserted_record = new_services.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_inserted_record": services_inserted_record},
    }
    return res


async def put_services_id(db: Session, raw_data: schemas.PutServicesId):
    id: int = raw_data.id
    name: str = raw_data.name
    duration_minutes: int = raw_data.duration_minutes

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.id == id))
    services_edited_record = query.first()

    if services_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "duration_minutes": duration_minutes,
        }.items():
            setattr(services_edited_record, key, value)

        db.commit()
        db.refresh(services_edited_record)

        services_edited_record = (
            services_edited_record.to_dict()
            if hasattr(services_edited_record, "to_dict")
            else vars(services_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_edited_record": services_edited_record},
    }
    return res


async def delete_services_id(db: Session, id: int):

    query = db.query(models.Services)
    query = query.filter(and_(models.Services.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        services_deleted = record_to_delete.to_dict()
    else:
        services_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"services_deleted": services_deleted},
    }
    return res


async def get_appointments(db: Session):

    query = db.query(models.Appointments)

    appointments_all = query.all()
    appointments_all = (
        [new_data.to_dict() for new_data in appointments_all]
        if appointments_all
        else appointments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_all": appointments_all},
    }
    return res


async def get_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    appointments_one = query.first()

    appointments_one = (
        (
            appointments_one.to_dict()
            if hasattr(appointments_one, "to_dict")
            else vars(appointments_one)
        )
        if appointments_one
        else appointments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_one": appointments_one},
    }
    return res


async def post_appointments(db: Session, raw_data: schemas.PostAppointments):
    client_id: int = raw_data.client_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id
    appointment_datetime: str = raw_data.appointment_datetime

    record_to_be_added = {
        "client_id": client_id,
        "service_id": service_id,
        "provider_id": provider_id,
        "appointment_datetime": appointment_datetime,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_inserted_record": appointments_inserted_record},
    }
    return res


async def put_appointments_id(db: Session, raw_data: schemas.PutAppointmentsId):
    id: int = raw_data.id
    client_id: int = raw_data.client_id
    provider_id: int = raw_data.provider_id
    service_id: int = raw_data.service_id
    appointment_datetime: str = raw_data.appointment_datetime

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "id": id,
            "client_id": client_id,
            "service_id": service_id,
            "provider_id": provider_id,
            "appointment_datetime": appointment_datetime,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()
        db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_edited_record": appointments_edited_record},
    }
    return res


async def get_availability_id(db: Session, id: int):

    query = db.query(models.Availability)
    query = query.filter(and_(models.Availability.id == id))

    availability_one = query.first()

    availability_one = (
        (
            availability_one.to_dict()
            if hasattr(availability_one, "to_dict")
            else vars(availability_one)
        )
        if availability_one
        else availability_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_one": availability_one},
    }
    return res


async def get_availability(db: Session):

    query = db.query(models.Availability)

    availability_all = query.all()
    availability_all = (
        [new_data.to_dict() for new_data in availability_all]
        if availability_all
        else availability_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_all": availability_all},
    }
    return res


async def post_availability(db: Session, raw_data: schemas.PostAvailability):
    provider_id: int = raw_data.provider_id
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time

    record_to_be_added = {
        "end_time": end_time,
        "start_time": start_time,
        "provider_id": provider_id,
    }
    new_availability = models.Availability(**record_to_be_added)
    db.add(new_availability)
    db.commit()
    db.refresh(new_availability)
    availability_inserted_record = new_availability.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_inserted_record": availability_inserted_record},
    }
    return res


async def put_availability_id(db: Session, raw_data: schemas.PutAvailabilityId):
    id: int = raw_data.id
    provider_id: int = raw_data.provider_id
    start_time: str = raw_data.start_time
    end_time: str = raw_data.end_time

    query = db.query(models.Availability)
    query = query.filter(and_(models.Availability.id == id))
    availability_edited_record = query.first()

    if availability_edited_record:
        for key, value in {
            "id": id,
            "end_time": end_time,
            "start_time": start_time,
            "provider_id": provider_id,
        }.items():
            setattr(availability_edited_record, key, value)

        db.commit()
        db.refresh(availability_edited_record)

        availability_edited_record = (
            availability_edited_record.to_dict()
            if hasattr(availability_edited_record, "to_dict")
            else vars(availability_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_edited_record": availability_edited_record},
    }
    return res


async def delete_availability_id(db: Session, id: int):

    query = db.query(models.Availability)
    query = query.filter(and_(models.Availability.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        availability_deleted = record_to_delete.to_dict()
    else:
        availability_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"availability_deleted": availability_deleted},
    }
    return res
