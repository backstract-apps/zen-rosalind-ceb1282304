from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_loyalty_rewards(request: Request, db: Session):

    query = db.query(models.LoyaltyRewards)

    loyalty_rewards_all = query.all()
    loyalty_rewards_all = (
        [new_data.to_dict() for new_data in loyalty_rewards_all]
        if loyalty_rewards_all
        else loyalty_rewards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loyalty_rewards_all": loyalty_rewards_all},
    }
    return res


async def get_loyalty_rewards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.LoyaltyRewards)
    query = query.filter(and_(models.LoyaltyRewards.id == id))

    loyalty_rewards_one = query.first()

    loyalty_rewards_one = (
        (
            loyalty_rewards_one.to_dict()
            if hasattr(loyalty_rewards_one, "to_dict")
            else vars(loyalty_rewards_one)
        )
        if loyalty_rewards_one
        else loyalty_rewards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loyalty_rewards_one": loyalty_rewards_one},
    }
    return res


async def post_loyalty_rewards(
    request: Request,
    db: Session,
    raw_data: schemas.PostLoyaltyRewards,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    reward_type: str = raw_data.reward_type
    miles_required: Union[int, float] = raw_data.miles_required
    min_tier: str = raw_data.min_tier
    is_active: Union[int, float] = raw_data.is_active
    valid_from: str = raw_data.valid_from
    valid_until: str = raw_data.valid_until

    record_to_be_added = {
        "id": id,
        "name": name,
        "min_tier": min_tier,
        "is_active": is_active,
        "valid_from": valid_from,
        "description": description,
        "reward_type": reward_type,
        "valid_until": valid_until,
        "miles_required": miles_required,
    }
    new_loyalty_rewards = models.LoyaltyRewards(**record_to_be_added)
    db.add(new_loyalty_rewards)
    db.commit()
    db.refresh(new_loyalty_rewards)
    loyalty_rewards_inserted_record = new_loyalty_rewards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loyalty_rewards_inserted_record": loyalty_rewards_inserted_record},
    }
    return res


async def get_flight_notifications(request: Request, db: Session):

    query = db.query(models.FlightNotifications)

    flight_notifications_all = query.all()
    flight_notifications_all = (
        [new_data.to_dict() for new_data in flight_notifications_all]
        if flight_notifications_all
        else flight_notifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"flight_notifications_all": flight_notifications_all},
    }
    return res


async def get_flight_notifications_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.FlightNotifications)
    query = query.filter(and_(models.FlightNotifications.id == id))

    flight_notifications_one = query.first()

    flight_notifications_one = (
        (
            flight_notifications_one.to_dict()
            if hasattr(flight_notifications_one, "to_dict")
            else vars(flight_notifications_one)
        )
        if flight_notifications_one
        else flight_notifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"flight_notifications_one": flight_notifications_one},
    }
    return res


async def post_flight_notifications(
    request: Request,
    db: Session,
    raw_data: schemas.PostFlightNotifications,
):
    id: Union[int, float] = raw_data.id
    flight_id: Union[int, float] = raw_data.flight_id
    user_id: Union[int, float] = raw_data.user_id
    notification_type: str = raw_data.notification_type
    channel: str = raw_data.channel
    title: str = raw_data.title
    message: str = raw_data.message
    is_sent: Union[int, float] = raw_data.is_sent
    sent_at: str = convert_to_datetime(raw_data.sent_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "title": title,
        "channel": channel,
        "is_sent": is_sent,
        "message": message,
        "sent_at": sent_at,
        "user_id": user_id,
        "flight_id": flight_id,
        "created_at": created_at,
        "notification_type": notification_type,
    }
    new_flight_notifications = models.FlightNotifications(**record_to_be_added)
    db.add(new_flight_notifications)
    db.commit()
    db.refresh(new_flight_notifications)
    flight_notifications_inserted_record = new_flight_notifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "flight_notifications_inserted_record": flight_notifications_inserted_record
        },
    }
    return res


async def put_flight_notifications_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFlightNotificationsId,
):
    id: Union[int, float] = raw_data.id
    flight_id: Union[int, float] = raw_data.flight_id
    user_id: Union[int, float] = raw_data.user_id
    notification_type: str = raw_data.notification_type
    channel: str = raw_data.channel
    title: str = raw_data.title
    message: str = raw_data.message
    is_sent: Union[int, float] = raw_data.is_sent
    sent_at: str = convert_to_datetime(raw_data.sent_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.FlightNotifications)
    query = query.filter(and_(models.FlightNotifications.id == id))
    flight_notifications_edited_record = query.first()

    if flight_notifications_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "channel": channel,
            "is_sent": is_sent,
            "message": message,
            "sent_at": sent_at,
            "user_id": user_id,
            "flight_id": flight_id,
            "created_at": created_at,
            "notification_type": notification_type,
        }.items():
            setattr(flight_notifications_edited_record, key, value)

        db.commit()

        db.refresh(flight_notifications_edited_record)

        flight_notifications_edited_record = (
            flight_notifications_edited_record.to_dict()
            if hasattr(flight_notifications_edited_record, "to_dict")
            else vars(flight_notifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "flight_notifications_edited_record": flight_notifications_edited_record
        },
    }
    return res


async def delete_flight_notifications_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.FlightNotifications)
    query = query.filter(and_(models.FlightNotifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        flight_notifications_deleted = record_to_delete.to_dict()
    else:
        flight_notifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"flight_notifications_deleted": flight_notifications_deleted},
    }
    return res


async def get_price_calendar(request: Request, db: Session):

    query = db.query(models.PriceCalendar)

    price_calendar_all = query.all()
    price_calendar_all = (
        [new_data.to_dict() for new_data in price_calendar_all]
        if price_calendar_all
        else price_calendar_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"price_calendar_all": price_calendar_all},
    }
    return res


async def get_price_calendar_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.PriceCalendar)
    query = query.filter(and_(models.PriceCalendar.id == id))

    price_calendar_one = query.first()

    price_calendar_one = (
        (
            price_calendar_one.to_dict()
            if hasattr(price_calendar_one, "to_dict")
            else vars(price_calendar_one)
        )
        if price_calendar_one
        else price_calendar_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"price_calendar_one": price_calendar_one},
    }
    return res


async def post_price_calendar(
    request: Request,
    db: Session,
    raw_data: schemas.PostPriceCalendar,
):
    id: Union[int, float] = raw_data.id
    origin_code: str = raw_data.origin_code
    destination_code: str = raw_data.destination_code
    travel_date: str = convert_to_datetime(raw_data.travel_date)
    cabin_class: str = raw_data.cabin_class
    lowest_price: float = raw_data.lowest_price
    seats_available: Union[int, float] = raw_data.seats_available
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "id": id,
        "updated_at": updated_at,
        "cabin_class": cabin_class,
        "origin_code": origin_code,
        "travel_date": travel_date,
        "lowest_price": lowest_price,
        "seats_available": seats_available,
        "destination_code": destination_code,
    }
    new_price_calendar = models.PriceCalendar(**record_to_be_added)
    db.add(new_price_calendar)
    db.commit()
    db.refresh(new_price_calendar)
    price_calendar_inserted_record = new_price_calendar.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"price_calendar_inserted_record": price_calendar_inserted_record},
    }
    return res


async def get_routes(request: Request, db: Session):

    query = db.query(models.Routes)

    routes_all = query.all()
    routes_all = (
        [new_data.to_dict() for new_data in routes_all] if routes_all else routes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"routes_all": routes_all},
    }
    return res


async def get_routes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Routes)
    query = query.filter(and_(models.Routes.id == id))

    routes_one = query.first()

    routes_one = (
        (routes_one.to_dict() if hasattr(routes_one, "to_dict") else vars(routes_one))
        if routes_one
        else routes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"routes_one": routes_one},
    }
    return res


async def post_routes(
    request: Request,
    db: Session,
    raw_data: schemas.PostRoutes,
):
    id: Union[int, float] = raw_data.id
    origin_code: str = raw_data.origin_code
    destination_code: str = raw_data.destination_code
    distance_km: Union[int, float] = raw_data.distance_km
    typical_duration_minutes: Union[int, float] = raw_data.typical_duration_minutes
    is_active: Union[int, float] = raw_data.is_active

    record_to_be_added = {
        "id": id,
        "is_active": is_active,
        "distance_km": distance_km,
        "origin_code": origin_code,
        "destination_code": destination_code,
        "typical_duration_minutes": typical_duration_minutes,
    }
    new_routes = models.Routes(**record_to_be_added)
    db.add(new_routes)
    db.commit()
    db.refresh(new_routes)
    routes_inserted_record = new_routes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"routes_inserted_record": routes_inserted_record},
    }
    return res


async def put_routes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRoutesId,
):
    id: Union[int, float] = raw_data.id
    origin_code: str = raw_data.origin_code
    destination_code: str = raw_data.destination_code
    distance_km: Union[int, float] = raw_data.distance_km
    typical_duration_minutes: Union[int, float] = raw_data.typical_duration_minutes
    is_active: Union[int, float] = raw_data.is_active

    query = db.query(models.Routes)
    query = query.filter(and_(models.Routes.id == id))
    routes_edited_record = query.first()

    if routes_edited_record:
        for key, value in {
            "id": id,
            "is_active": is_active,
            "distance_km": distance_km,
            "origin_code": origin_code,
            "destination_code": destination_code,
            "typical_duration_minutes": typical_duration_minutes,
        }.items():
            setattr(routes_edited_record, key, value)

        db.commit()

        db.refresh(routes_edited_record)

        routes_edited_record = (
            routes_edited_record.to_dict()
            if hasattr(routes_edited_record, "to_dict")
            else vars(routes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"routes_edited_record": routes_edited_record},
    }
    return res


async def delete_routes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Routes)
    query = query.filter(and_(models.Routes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        routes_deleted = record_to_delete.to_dict()
    else:
        routes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"routes_deleted": routes_deleted},
    }
    return res


async def get_aircraft_types(request: Request, db: Session):

    query = db.query(models.AircraftTypes)

    aircraft_types_all = query.all()
    aircraft_types_all = (
        [new_data.to_dict() for new_data in aircraft_types_all]
        if aircraft_types_all
        else aircraft_types_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"aircraft_types_all": aircraft_types_all},
    }
    return res


async def get_aircraft_types_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AircraftTypes)
    query = query.filter(and_(models.AircraftTypes.id == id))

    aircraft_types_one = query.first()

    aircraft_types_one = (
        (
            aircraft_types_one.to_dict()
            if hasattr(aircraft_types_one, "to_dict")
            else vars(aircraft_types_one)
        )
        if aircraft_types_one
        else aircraft_types_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"aircraft_types_one": aircraft_types_one},
    }
    return res


async def post_aircraft_types(
    request: Request,
    db: Session,
    raw_data: schemas.PostAircraftTypes,
):
    id: Union[int, float] = raw_data.id
    model: str = raw_data.model
    total_seats: Union[int, float] = raw_data.total_seats
    economy_seats: Union[int, float] = raw_data.economy_seats
    business_seats: Union[int, float] = raw_data.business_seats
    first_class_seats: Union[int, float] = raw_data.first_class_seats

    record_to_be_added = {
        "id": id,
        "model": model,
        "total_seats": total_seats,
        "economy_seats": economy_seats,
        "business_seats": business_seats,
        "first_class_seats": first_class_seats,
    }
    new_aircraft_types = models.AircraftTypes(**record_to_be_added)
    db.add(new_aircraft_types)
    db.commit()
    db.refresh(new_aircraft_types)
    aircraft_types_inserted_record = new_aircraft_types.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"aircraft_types_inserted_record": aircraft_types_inserted_record},
    }
    return res


async def put_aircraft_types_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAircraftTypesId,
):
    id: Union[int, float] = raw_data.id
    model: str = raw_data.model
    total_seats: Union[int, float] = raw_data.total_seats
    economy_seats: Union[int, float] = raw_data.economy_seats
    business_seats: Union[int, float] = raw_data.business_seats
    first_class_seats: Union[int, float] = raw_data.first_class_seats

    query = db.query(models.AircraftTypes)
    query = query.filter(and_(models.AircraftTypes.id == id))
    aircraft_types_edited_record = query.first()

    if aircraft_types_edited_record:
        for key, value in {
            "id": id,
            "model": model,
            "total_seats": total_seats,
            "economy_seats": economy_seats,
            "business_seats": business_seats,
            "first_class_seats": first_class_seats,
        }.items():
            setattr(aircraft_types_edited_record, key, value)

        db.commit()

        db.refresh(aircraft_types_edited_record)

        aircraft_types_edited_record = (
            aircraft_types_edited_record.to_dict()
            if hasattr(aircraft_types_edited_record, "to_dict")
            else vars(aircraft_types_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"aircraft_types_edited_record": aircraft_types_edited_record},
    }
    return res


async def delete_aircraft_types_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AircraftTypes)
    query = query.filter(and_(models.AircraftTypes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        aircraft_types_deleted = record_to_delete.to_dict()
    else:
        aircraft_types_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"aircraft_types_deleted": aircraft_types_deleted},
    }
    return res


async def get_airports(request: Request, db: Session):

    query = db.query(models.Airports)

    airports_all = query.all()
    airports_all = (
        [new_data.to_dict() for new_data in airports_all]
        if airports_all
        else airports_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"airports_all": airports_all},
    }
    return res


async def get_airports_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Airports)
    query = query.filter(and_(models.Airports.id == id))

    airports_one = query.first()

    airports_one = (
        (
            airports_one.to_dict()
            if hasattr(airports_one, "to_dict")
            else vars(airports_one)
        )
        if airports_one
        else airports_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"airports_one": airports_one},
    }
    return res


async def post_airports(
    request: Request,
    db: Session,
    raw_data: schemas.PostAirports,
):
    id: Union[int, float] = raw_data.id
    iata_code: str = raw_data.iata_code
    icao_code: str = raw_data.icao_code
    name: str = raw_data.name
    city: str = raw_data.city
    country: str = raw_data.country
    timezone: str = raw_data.timezone
    latitude: float = raw_data.latitude
    longitude: float = raw_data.longitude

    record_to_be_added = {
        "id": id,
        "city": city,
        "name": name,
        "country": country,
        "latitude": latitude,
        "timezone": timezone,
        "iata_code": iata_code,
        "icao_code": icao_code,
        "longitude": longitude,
    }
    new_airports = models.Airports(**record_to_be_added)
    db.add(new_airports)
    db.commit()
    db.refresh(new_airports)
    airports_inserted_record = new_airports.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"airports_inserted_record": airports_inserted_record},
    }
    return res


async def put_airports_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAirportsId,
):
    id: Union[int, float] = raw_data.id
    iata_code: str = raw_data.iata_code
    icao_code: str = raw_data.icao_code
    name: str = raw_data.name
    city: str = raw_data.city
    country: str = raw_data.country
    timezone: str = raw_data.timezone
    latitude: float = raw_data.latitude
    longitude: float = raw_data.longitude

    query = db.query(models.Airports)
    query = query.filter(and_(models.Airports.id == id))
    airports_edited_record = query.first()

    if airports_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "name": name,
            "country": country,
            "latitude": latitude,
            "timezone": timezone,
            "iata_code": iata_code,
            "icao_code": icao_code,
            "longitude": longitude,
        }.items():
            setattr(airports_edited_record, key, value)

        db.commit()

        db.refresh(airports_edited_record)

        airports_edited_record = (
            airports_edited_record.to_dict()
            if hasattr(airports_edited_record, "to_dict")
            else vars(airports_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"airports_edited_record": airports_edited_record},
    }
    return res


async def delete_airports_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Airports)
    query = query.filter(and_(models.Airports.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        airports_deleted = record_to_delete.to_dict()
    else:
        airports_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"airports_deleted": airports_deleted},
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone: str = raw_data.phone
    date_of_birth: str = raw_data.date_of_birth
    nationality: str = raw_data.nationality
    passport_number: str = raw_data.passport_number
    passport_expiry: str = convert_to_datetime(raw_data.passport_expiry)
    miles_balance: Union[int, float] = raw_data.miles_balance
    loyalty_tier: str = raw_data.loyalty_tier

    record_to_be_added = {
        "id": id,
        "phone": phone,
        "user_id": user_id,
        "last_name": last_name,
        "first_name": first_name,
        "nationality": nationality,
        "loyalty_tier": loyalty_tier,
        "date_of_birth": date_of_birth,
        "miles_balance": miles_balance,
        "passport_expiry": passport_expiry,
        "passport_number": passport_number,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone: str = raw_data.phone
    date_of_birth: str = raw_data.date_of_birth
    nationality: str = raw_data.nationality
    passport_number: str = raw_data.passport_number
    passport_expiry: str = convert_to_datetime(raw_data.passport_expiry)
    miles_balance: Union[int, float] = raw_data.miles_balance
    loyalty_tier: str = raw_data.loyalty_tier

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "phone": phone,
            "user_id": user_id,
            "last_name": last_name,
            "first_name": first_name,
            "nationality": nationality,
            "loyalty_tier": loyalty_tier,
            "date_of_birth": date_of_birth,
            "miles_balance": miles_balance,
            "passport_expiry": passport_expiry,
            "passport_number": passport_number,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_notification_preferences(request: Request, db: Session):

    query = db.query(models.NotificationPreferences)

    notification_preferences_all = query.all()
    notification_preferences_all = (
        [new_data.to_dict() for new_data in notification_preferences_all]
        if notification_preferences_all
        else notification_preferences_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notification_preferences_all": notification_preferences_all},
    }
    return res


async def get_notification_preferences_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.NotificationPreferences)
    query = query.filter(and_(models.NotificationPreferences.id == id))

    notification_preferences_one = query.first()

    notification_preferences_one = (
        (
            notification_preferences_one.to_dict()
            if hasattr(notification_preferences_one, "to_dict")
            else vars(notification_preferences_one)
        )
        if notification_preferences_one
        else notification_preferences_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notification_preferences_one": notification_preferences_one},
    }
    return res


async def post_notification_preferences(
    request: Request,
    db: Session,
    raw_data: schemas.PostNotificationPreferences,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    email_flight_status: Union[int, float] = raw_data.email_flight_status
    email_booking_confirmation: Union[int, float] = raw_data.email_booking_confirmation
    email_check_in_reminder: Union[int, float] = raw_data.email_check_in_reminder
    email_promotions: Union[int, float] = raw_data.email_promotions
    push_flight_status: Union[int, float] = raw_data.push_flight_status
    push_gate_changes: Union[int, float] = raw_data.push_gate_changes
    push_boarding_call: Union[int, float] = raw_data.push_boarding_call
    push_promotions: Union[int, float] = raw_data.push_promotions
    sms_flight_status: Union[int, float] = raw_data.sms_flight_status
    sms_check_in_reminder: Union[int, float] = raw_data.sms_check_in_reminder

    record_to_be_added = {
        "id": id,
        "user_id": user_id,
        "push_promotions": push_promotions,
        "email_promotions": email_promotions,
        "push_gate_changes": push_gate_changes,
        "sms_flight_status": sms_flight_status,
        "push_boarding_call": push_boarding_call,
        "push_flight_status": push_flight_status,
        "email_flight_status": email_flight_status,
        "sms_check_in_reminder": sms_check_in_reminder,
        "email_check_in_reminder": email_check_in_reminder,
        "email_booking_confirmation": email_booking_confirmation,
    }
    new_notification_preferences = models.NotificationPreferences(**record_to_be_added)
    db.add(new_notification_preferences)
    db.commit()
    db.refresh(new_notification_preferences)
    notification_preferences_inserted_record = new_notification_preferences.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "notification_preferences_inserted_record": notification_preferences_inserted_record
        },
    }
    return res


async def put_notification_preferences_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutNotificationPreferencesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    email_flight_status: Union[int, float] = raw_data.email_flight_status
    email_booking_confirmation: Union[int, float] = raw_data.email_booking_confirmation
    email_check_in_reminder: Union[int, float] = raw_data.email_check_in_reminder
    email_promotions: Union[int, float] = raw_data.email_promotions
    push_flight_status: Union[int, float] = raw_data.push_flight_status
    push_gate_changes: Union[int, float] = raw_data.push_gate_changes
    push_boarding_call: Union[int, float] = raw_data.push_boarding_call
    push_promotions: Union[int, float] = raw_data.push_promotions
    sms_flight_status: Union[int, float] = raw_data.sms_flight_status
    sms_check_in_reminder: Union[int, float] = raw_data.sms_check_in_reminder

    query = db.query(models.NotificationPreferences)
    query = query.filter(and_(models.NotificationPreferences.id == id))
    notification_preferences_edited_record = query.first()

    if notification_preferences_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "push_promotions": push_promotions,
            "email_promotions": email_promotions,
            "push_gate_changes": push_gate_changes,
            "sms_flight_status": sms_flight_status,
            "push_boarding_call": push_boarding_call,
            "push_flight_status": push_flight_status,
            "email_flight_status": email_flight_status,
            "sms_check_in_reminder": sms_check_in_reminder,
            "email_check_in_reminder": email_check_in_reminder,
            "email_booking_confirmation": email_booking_confirmation,
        }.items():
            setattr(notification_preferences_edited_record, key, value)

        db.commit()

        db.refresh(notification_preferences_edited_record)

        notification_preferences_edited_record = (
            notification_preferences_edited_record.to_dict()
            if hasattr(notification_preferences_edited_record, "to_dict")
            else vars(notification_preferences_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "notification_preferences_edited_record": notification_preferences_edited_record
        },
    }
    return res


async def get_booking_ancillaries(request: Request, db: Session):

    query = db.query(models.BookingAncillaries)

    booking_ancillaries_all = query.all()
    booking_ancillaries_all = (
        [new_data.to_dict() for new_data in booking_ancillaries_all]
        if booking_ancillaries_all
        else booking_ancillaries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"booking_ancillaries_all": booking_ancillaries_all},
    }
    return res


async def get_booking_ancillaries_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.BookingAncillaries)
    query = query.filter(and_(models.BookingAncillaries.id == id))

    booking_ancillaries_one = query.first()

    booking_ancillaries_one = (
        (
            booking_ancillaries_one.to_dict()
            if hasattr(booking_ancillaries_one, "to_dict")
            else vars(booking_ancillaries_one)
        )
        if booking_ancillaries_one
        else booking_ancillaries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"booking_ancillaries_one": booking_ancillaries_one},
    }
    return res


async def post_booking_ancillaries(
    request: Request,
    db: Session,
    raw_data: schemas.PostBookingAncillaries,
):
    id: Union[int, float] = raw_data.id
    booking_id: Union[int, float] = raw_data.booking_id
    ancillary_type: str = raw_data.ancillary_type
    description: str = raw_data.description
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price
    total_price: float = raw_data.total_price

    record_to_be_added = {
        "id": id,
        "quantity": quantity,
        "booking_id": booking_id,
        "unit_price": unit_price,
        "description": description,
        "total_price": total_price,
        "ancillary_type": ancillary_type,
    }
    new_booking_ancillaries = models.BookingAncillaries(**record_to_be_added)
    db.add(new_booking_ancillaries)
    db.commit()
    db.refresh(new_booking_ancillaries)
    booking_ancillaries_inserted_record = new_booking_ancillaries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "booking_ancillaries_inserted_record": booking_ancillaries_inserted_record
        },
    }
    return res


async def put_booking_ancillaries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBookingAncillariesId,
):
    id: Union[int, float] = raw_data.id
    booking_id: Union[int, float] = raw_data.booking_id
    ancillary_type: str = raw_data.ancillary_type
    description: str = raw_data.description
    quantity: Union[int, float] = raw_data.quantity
    unit_price: float = raw_data.unit_price
    total_price: float = raw_data.total_price

    query = db.query(models.BookingAncillaries)
    query = query.filter(and_(models.BookingAncillaries.id == id))
    booking_ancillaries_edited_record = query.first()

    if booking_ancillaries_edited_record:
        for key, value in {
            "id": id,
            "quantity": quantity,
            "booking_id": booking_id,
            "unit_price": unit_price,
            "description": description,
            "total_price": total_price,
            "ancillary_type": ancillary_type,
        }.items():
            setattr(booking_ancillaries_edited_record, key, value)

        db.commit()

        db.refresh(booking_ancillaries_edited_record)

        booking_ancillaries_edited_record = (
            booking_ancillaries_edited_record.to_dict()
            if hasattr(booking_ancillaries_edited_record, "to_dict")
            else vars(booking_ancillaries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "booking_ancillaries_edited_record": booking_ancillaries_edited_record
        },
    }
    return res


async def delete_booking_ancillaries_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.BookingAncillaries)
    query = query.filter(and_(models.BookingAncillaries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        booking_ancillaries_deleted = record_to_delete.to_dict()
    else:
        booking_ancillaries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"booking_ancillaries_deleted": booking_ancillaries_deleted},
    }
    return res


async def get_admin_users(request: Request, db: Session):

    query = db.query(models.AdminUsers)

    admin_users_all = query.all()
    admin_users_all = (
        [new_data.to_dict() for new_data in admin_users_all]
        if admin_users_all
        else admin_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_all": admin_users_all},
    }
    return res


async def get_admin_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))

    admin_users_one = query.first()

    admin_users_one = (
        (
            admin_users_one.to_dict()
            if hasattr(admin_users_one, "to_dict")
            else vars(admin_users_one)
        )
        if admin_users_one
        else admin_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_one": admin_users_one},
    }
    return res


async def post_admin_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostAdminUsers,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    employee_id: str = raw_data.employee_id
    department: str = raw_data.department
    access_level: str = raw_data.access_level
    is_active: Union[int, float] = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "user_id": user_id,
        "is_active": is_active,
        "created_at": created_at,
        "department": department,
        "employee_id": employee_id,
        "access_level": access_level,
    }
    new_admin_users = models.AdminUsers(**record_to_be_added)
    db.add(new_admin_users)
    db.commit()
    db.refresh(new_admin_users)
    admin_users_inserted_record = new_admin_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_inserted_record": admin_users_inserted_record},
    }
    return res


async def put_admin_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAdminUsersId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    employee_id: str = raw_data.employee_id
    department: str = raw_data.department
    access_level: str = raw_data.access_level
    is_active: Union[int, float] = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))
    admin_users_edited_record = query.first()

    if admin_users_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_active": is_active,
            "created_at": created_at,
            "department": department,
            "employee_id": employee_id,
            "access_level": access_level,
        }.items():
            setattr(admin_users_edited_record, key, value)

        db.commit()

        db.refresh(admin_users_edited_record)

        admin_users_edited_record = (
            admin_users_edited_record.to_dict()
            if hasattr(admin_users_edited_record, "to_dict")
            else vars(admin_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_edited_record": admin_users_edited_record},
    }
    return res


async def delete_admin_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        admin_users_deleted = record_to_delete.to_dict()
    else:
        admin_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_deleted": admin_users_deleted},
    }
    return res


async def get_app_user_analytics(request: Request, db: Session):

    query = db.query(models.AppUserAnalytics)

    app_user_analytics_all = query.all()
    app_user_analytics_all = (
        [new_data.to_dict() for new_data in app_user_analytics_all]
        if app_user_analytics_all
        else app_user_analytics_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_user_analytics_all": app_user_analytics_all},
    }
    return res


async def get_app_user_analytics_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AppUserAnalytics)
    query = query.filter(and_(models.AppUserAnalytics.id == id))

    app_user_analytics_one = query.first()

    app_user_analytics_one = (
        (
            app_user_analytics_one.to_dict()
            if hasattr(app_user_analytics_one, "to_dict")
            else vars(app_user_analytics_one)
        )
        if app_user_analytics_one
        else app_user_analytics_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_user_analytics_one": app_user_analytics_one},
    }
    return res


async def post_app_user_analytics(
    request: Request,
    db: Session,
    raw_data: schemas.PostAppUserAnalytics,
):
    id: Union[int, float] = raw_data.id
    session_id: str = raw_data.session_id
    action: str = raw_data.action
    version: str = raw_data.version
    timestamp: str = raw_data.timestamp
    user_agent: str = raw_data.user_agent
    locale: str = raw_data.locale
    location: str = raw_data.location
    referrer: str = raw_data.referrer
    pathname: str = raw_data.pathname
    href: str = raw_data.href
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "href": href,
        "action": action,
        "locale": locale,
        "version": version,
        "location": location,
        "pathname": pathname,
        "referrer": referrer,
        "timestamp": timestamp,
        "created_at": created_at,
        "session_id": session_id,
        "user_agent": user_agent,
    }
    new_app_user_analytics = models.AppUserAnalytics(**record_to_be_added)
    db.add(new_app_user_analytics)
    db.commit()
    db.refresh(new_app_user_analytics)
    app_user_analytics_inserted_record = new_app_user_analytics.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "app_user_analytics_inserted_record": app_user_analytics_inserted_record
        },
    }
    return res


async def put_app_user_analytics_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAppUserAnalyticsId,
):
    id: Union[int, float] = raw_data.id
    session_id: str = raw_data.session_id
    action: str = raw_data.action
    version: str = raw_data.version
    timestamp: str = raw_data.timestamp
    user_agent: str = raw_data.user_agent
    locale: str = raw_data.locale
    location: str = raw_data.location
    referrer: str = raw_data.referrer
    pathname: str = raw_data.pathname
    href: str = raw_data.href
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.AppUserAnalytics)
    query = query.filter(and_(models.AppUserAnalytics.id == id))
    app_user_analytics_edited_record = query.first()

    if app_user_analytics_edited_record:
        for key, value in {
            "id": id,
            "href": href,
            "action": action,
            "locale": locale,
            "version": version,
            "location": location,
            "pathname": pathname,
            "referrer": referrer,
            "timestamp": timestamp,
            "created_at": created_at,
            "session_id": session_id,
            "user_agent": user_agent,
        }.items():
            setattr(app_user_analytics_edited_record, key, value)

        db.commit()

        db.refresh(app_user_analytics_edited_record)

        app_user_analytics_edited_record = (
            app_user_analytics_edited_record.to_dict()
            if hasattr(app_user_analytics_edited_record, "to_dict")
            else vars(app_user_analytics_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_user_analytics_edited_record": app_user_analytics_edited_record},
    }
    return res


async def put_price_calendar_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPriceCalendarId,
):
    id: Union[int, float] = raw_data.id
    origin_code: str = raw_data.origin_code
    destination_code: str = raw_data.destination_code
    travel_date: str = convert_to_datetime(raw_data.travel_date)
    cabin_class: str = raw_data.cabin_class
    lowest_price: float = raw_data.lowest_price
    seats_available: Union[int, float] = raw_data.seats_available
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.PriceCalendar)
    query = query.filter(and_(models.PriceCalendar.id == id))
    price_calendar_edited_record = query.first()

    if price_calendar_edited_record:
        for key, value in {
            "id": id,
            "updated_at": updated_at,
            "cabin_class": cabin_class,
            "origin_code": origin_code,
            "travel_date": travel_date,
            "lowest_price": lowest_price,
            "seats_available": seats_available,
            "destination_code": destination_code,
        }.items():
            setattr(price_calendar_edited_record, key, value)

        db.commit()

        db.refresh(price_calendar_edited_record)

        price_calendar_edited_record = (
            price_calendar_edited_record.to_dict()
            if hasattr(price_calendar_edited_record, "to_dict")
            else vars(price_calendar_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"price_calendar_edited_record": price_calendar_edited_record},
    }
    return res


async def delete_price_calendar_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.PriceCalendar)
    query = query.filter(and_(models.PriceCalendar.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        price_calendar_deleted = record_to_delete.to_dict()
    else:
        price_calendar_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"price_calendar_deleted": price_calendar_deleted},
    }
    return res


async def get_saved_payment_methods(request: Request, db: Session):

    query = db.query(models.SavedPaymentMethods)

    saved_payment_methods_all = query.all()
    saved_payment_methods_all = (
        [new_data.to_dict() for new_data in saved_payment_methods_all]
        if saved_payment_methods_all
        else saved_payment_methods_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_payment_methods_all": saved_payment_methods_all},
    }
    return res


async def get_saved_payment_methods_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.SavedPaymentMethods)
    query = query.filter(and_(models.SavedPaymentMethods.id == id))

    saved_payment_methods_one = query.first()

    saved_payment_methods_one = (
        (
            saved_payment_methods_one.to_dict()
            if hasattr(saved_payment_methods_one, "to_dict")
            else vars(saved_payment_methods_one)
        )
        if saved_payment_methods_one
        else saved_payment_methods_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_payment_methods_one": saved_payment_methods_one},
    }
    return res


async def delete_notification_preferences_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.NotificationPreferences)
    query = query.filter(and_(models.NotificationPreferences.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notification_preferences_deleted = record_to_delete.to_dict()
    else:
        notification_preferences_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notification_preferences_deleted": notification_preferences_deleted},
    }
    return res


async def delete_app_user_analytics_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AppUserAnalytics)
    query = query.filter(and_(models.AppUserAnalytics.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        app_user_analytics_deleted = record_to_delete.to_dict()
    else:
        app_user_analytics_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_user_analytics_deleted": app_user_analytics_deleted},
    }
    return res


async def get_seats(request: Request, db: Session):

    query = db.query(models.Seats)

    seats_all = query.all()
    seats_all = (
        [new_data.to_dict() for new_data in seats_all] if seats_all else seats_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"seats_all": seats_all},
    }
    return res


async def get_seats_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Seats)
    query = query.filter(and_(models.Seats.id == id))

    seats_one = query.first()

    seats_one = (
        (seats_one.to_dict() if hasattr(seats_one, "to_dict") else vars(seats_one))
        if seats_one
        else seats_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"seats_one": seats_one},
    }
    return res


async def post_seats(
    request: Request,
    db: Session,
    raw_data: schemas.PostSeats,
):
    id: Union[int, float] = raw_data.id
    flight_id: Union[int, float] = raw_data.flight_id
    seat_number: str = raw_data.seat_number
    cabin_class: str = raw_data.cabin_class
    is_available: Union[int, float] = raw_data.is_available
    is_extra_legroom: Union[int, float] = raw_data.is_extra_legroom
    is_window: Union[int, float] = raw_data.is_window
    is_aisle: Union[int, float] = raw_data.is_aisle
    price_surcharge: float = raw_data.price_surcharge

    record_to_be_added = {
        "id": id,
        "is_aisle": is_aisle,
        "flight_id": flight_id,
        "is_window": is_window,
        "cabin_class": cabin_class,
        "seat_number": seat_number,
        "is_available": is_available,
        "price_surcharge": price_surcharge,
        "is_extra_legroom": is_extra_legroom,
    }
    new_seats = models.Seats(**record_to_be_added)
    db.add(new_seats)
    db.commit()
    db.refresh(new_seats)
    seats_inserted_record = new_seats.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"seats_inserted_record": seats_inserted_record},
    }
    return res


async def put_seats_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSeatsId,
):
    id: Union[int, float] = raw_data.id
    flight_id: Union[int, float] = raw_data.flight_id
    seat_number: str = raw_data.seat_number
    cabin_class: str = raw_data.cabin_class
    is_available: Union[int, float] = raw_data.is_available
    is_extra_legroom: Union[int, float] = raw_data.is_extra_legroom
    is_window: Union[int, float] = raw_data.is_window
    is_aisle: Union[int, float] = raw_data.is_aisle
    price_surcharge: float = raw_data.price_surcharge

    query = db.query(models.Seats)
    query = query.filter(and_(models.Seats.id == id))
    seats_edited_record = query.first()

    if seats_edited_record:
        for key, value in {
            "id": id,
            "is_aisle": is_aisle,
            "flight_id": flight_id,
            "is_window": is_window,
            "cabin_class": cabin_class,
            "seat_number": seat_number,
            "is_available": is_available,
            "price_surcharge": price_surcharge,
            "is_extra_legroom": is_extra_legroom,
        }.items():
            setattr(seats_edited_record, key, value)

        db.commit()

        db.refresh(seats_edited_record)

        seats_edited_record = (
            seats_edited_record.to_dict()
            if hasattr(seats_edited_record, "to_dict")
            else vars(seats_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"seats_edited_record": seats_edited_record},
    }
    return res


async def get_loyalty_accounts(request: Request, db: Session):

    query = db.query(models.LoyaltyAccounts)

    loyalty_accounts_all = query.all()
    loyalty_accounts_all = (
        [new_data.to_dict() for new_data in loyalty_accounts_all]
        if loyalty_accounts_all
        else loyalty_accounts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loyalty_accounts_all": loyalty_accounts_all},
    }
    return res


async def get_loyalty_accounts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.LoyaltyAccounts)
    query = query.filter(and_(models.LoyaltyAccounts.id == id))

    loyalty_accounts_one = query.first()

    loyalty_accounts_one = (
        (
            loyalty_accounts_one.to_dict()
            if hasattr(loyalty_accounts_one, "to_dict")
            else vars(loyalty_accounts_one)
        )
        if loyalty_accounts_one
        else loyalty_accounts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loyalty_accounts_one": loyalty_accounts_one},
    }
    return res


async def post_loyalty_accounts(
    request: Request,
    db: Session,
    raw_data: schemas.PostLoyaltyAccounts,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    member_number: str = raw_data.member_number
    tier: str = raw_data.tier
    miles_balance: Union[int, float] = raw_data.miles_balance
    lifetime_miles: Union[int, float] = raw_data.lifetime_miles
    tier_expiry_date: str = convert_to_datetime(raw_data.tier_expiry_date)
    enrolled_at: str = convert_to_datetime(raw_data.enrolled_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "id": id,
        "tier": tier,
        "user_id": user_id,
        "updated_at": updated_at,
        "enrolled_at": enrolled_at,
        "member_number": member_number,
        "miles_balance": miles_balance,
        "lifetime_miles": lifetime_miles,
        "tier_expiry_date": tier_expiry_date,
    }
    new_loyalty_accounts = models.LoyaltyAccounts(**record_to_be_added)
    db.add(new_loyalty_accounts)
    db.commit()
    db.refresh(new_loyalty_accounts)
    loyalty_accounts_inserted_record = new_loyalty_accounts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loyalty_accounts_inserted_record": loyalty_accounts_inserted_record},
    }
    return res


async def put_loyalty_accounts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLoyaltyAccountsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    member_number: str = raw_data.member_number
    tier: str = raw_data.tier
    miles_balance: Union[int, float] = raw_data.miles_balance
    lifetime_miles: Union[int, float] = raw_data.lifetime_miles
    tier_expiry_date: str = convert_to_datetime(raw_data.tier_expiry_date)
    enrolled_at: str = convert_to_datetime(raw_data.enrolled_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.LoyaltyAccounts)
    query = query.filter(and_(models.LoyaltyAccounts.id == id))
    loyalty_accounts_edited_record = query.first()

    if loyalty_accounts_edited_record:
        for key, value in {
            "id": id,
            "tier": tier,
            "user_id": user_id,
            "updated_at": updated_at,
            "enrolled_at": enrolled_at,
            "member_number": member_number,
            "miles_balance": miles_balance,
            "lifetime_miles": lifetime_miles,
            "tier_expiry_date": tier_expiry_date,
        }.items():
            setattr(loyalty_accounts_edited_record, key, value)

        db.commit()

        db.refresh(loyalty_accounts_edited_record)

        loyalty_accounts_edited_record = (
            loyalty_accounts_edited_record.to_dict()
            if hasattr(loyalty_accounts_edited_record, "to_dict")
            else vars(loyalty_accounts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loyalty_accounts_edited_record": loyalty_accounts_edited_record},
    }
    return res


async def get_payments(request: Request, db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def get_payments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def post_payments(
    request: Request,
    db: Session,
    raw_data: schemas.PostPayments,
):
    id: Union[int, float] = raw_data.id
    booking_id: Union[int, float] = raw_data.booking_id
    amount: float = raw_data.amount
    currency: str = raw_data.currency
    payment_method: str = raw_data.payment_method
    payment_provider: str = raw_data.payment_provider
    transaction_id: str = raw_data.transaction_id
    status: str = raw_data.status
    paid_at: str = convert_to_datetime(raw_data.paid_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "amount": amount,
        "status": status,
        "paid_at": paid_at,
        "currency": currency,
        "booking_id": booking_id,
        "created_at": created_at,
        "payment_method": payment_method,
        "transaction_id": transaction_id,
        "payment_provider": payment_provider,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_payments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPaymentsId,
):
    id: Union[int, float] = raw_data.id
    booking_id: Union[int, float] = raw_data.booking_id
    amount: float = raw_data.amount
    currency: str = raw_data.currency
    payment_method: str = raw_data.payment_method
    payment_provider: str = raw_data.payment_provider
    transaction_id: str = raw_data.transaction_id
    status: str = raw_data.status
    paid_at: str = convert_to_datetime(raw_data.paid_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "paid_at": paid_at,
            "currency": currency,
            "booking_id": booking_id,
            "created_at": created_at,
            "payment_method": payment_method,
            "transaction_id": transaction_id,
            "payment_provider": payment_provider,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()

        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_operational_alerts(request: Request, db: Session):

    query = db.query(models.OperationalAlerts)

    operational_alerts_all = query.all()
    operational_alerts_all = (
        [new_data.to_dict() for new_data in operational_alerts_all]
        if operational_alerts_all
        else operational_alerts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operational_alerts_all": operational_alerts_all},
    }
    return res


async def get_operational_alerts_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.OperationalAlerts)
    query = query.filter(and_(models.OperationalAlerts.id == id))

    operational_alerts_one = query.first()

    operational_alerts_one = (
        (
            operational_alerts_one.to_dict()
            if hasattr(operational_alerts_one, "to_dict")
            else vars(operational_alerts_one)
        )
        if operational_alerts_one
        else operational_alerts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operational_alerts_one": operational_alerts_one},
    }
    return res


async def post_operational_alerts(
    request: Request,
    db: Session,
    raw_data: schemas.PostOperationalAlerts,
):
    id: Union[int, float] = raw_data.id
    created_by_admin_id: Union[int, float] = raw_data.created_by_admin_id
    flight_id: Union[int, float] = raw_data.flight_id
    alert_type: str = raw_data.alert_type
    severity: str = raw_data.severity
    title: str = raw_data.title
    message: str = raw_data.message
    is_published: Union[int, float] = raw_data.is_published
    published_at: str = convert_to_datetime(raw_data.published_at)
    expires_at: str = convert_to_datetime(raw_data.expires_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "title": title,
        "message": message,
        "severity": severity,
        "flight_id": flight_id,
        "alert_type": alert_type,
        "created_at": created_at,
        "expires_at": expires_at,
        "is_published": is_published,
        "published_at": published_at,
        "created_by_admin_id": created_by_admin_id,
    }
    new_operational_alerts = models.OperationalAlerts(**record_to_be_added)
    db.add(new_operational_alerts)
    db.commit()
    db.refresh(new_operational_alerts)
    operational_alerts_inserted_record = new_operational_alerts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "operational_alerts_inserted_record": operational_alerts_inserted_record
        },
    }
    return res


async def put_operational_alerts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOperationalAlertsId,
):
    id: Union[int, float] = raw_data.id
    created_by_admin_id: Union[int, float] = raw_data.created_by_admin_id
    flight_id: Union[int, float] = raw_data.flight_id
    alert_type: str = raw_data.alert_type
    severity: str = raw_data.severity
    title: str = raw_data.title
    message: str = raw_data.message
    is_published: Union[int, float] = raw_data.is_published
    published_at: str = convert_to_datetime(raw_data.published_at)
    expires_at: str = convert_to_datetime(raw_data.expires_at)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.OperationalAlerts)
    query = query.filter(and_(models.OperationalAlerts.id == id))
    operational_alerts_edited_record = query.first()

    if operational_alerts_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "message": message,
            "severity": severity,
            "flight_id": flight_id,
            "alert_type": alert_type,
            "created_at": created_at,
            "expires_at": expires_at,
            "is_published": is_published,
            "published_at": published_at,
            "created_by_admin_id": created_by_admin_id,
        }.items():
            setattr(operational_alerts_edited_record, key, value)

        db.commit()

        db.refresh(operational_alerts_edited_record)

        operational_alerts_edited_record = (
            operational_alerts_edited_record.to_dict()
            if hasattr(operational_alerts_edited_record, "to_dict")
            else vars(operational_alerts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operational_alerts_edited_record": operational_alerts_edited_record},
    }
    return res


async def get_boarding_passes(request: Request, db: Session):

    query = db.query(models.BoardingPasses)

    boarding_passes_all = query.all()
    boarding_passes_all = (
        [new_data.to_dict() for new_data in boarding_passes_all]
        if boarding_passes_all
        else boarding_passes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boarding_passes_all": boarding_passes_all},
    }
    return res


async def get_boarding_passes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.BoardingPasses)
    query = query.filter(and_(models.BoardingPasses.id == id))

    boarding_passes_one = query.first()

    boarding_passes_one = (
        (
            boarding_passes_one.to_dict()
            if hasattr(boarding_passes_one, "to_dict")
            else vars(boarding_passes_one)
        )
        if boarding_passes_one
        else boarding_passes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boarding_passes_one": boarding_passes_one},
    }
    return res


async def post_boarding_passes(
    request: Request,
    db: Session,
    raw_data: schemas.PostBoardingPasses,
):
    id: Union[int, float] = raw_data.id
    booking_id: Union[int, float] = raw_data.booking_id
    qr_code: str = raw_data.qr_code
    gate: str = raw_data.gate
    terminal: str = raw_data.terminal
    boarding_time: str = convert_to_datetime(raw_data.boarding_time)
    issued_at_dt: str = convert_to_datetime(raw_data.issued_at_dt)

    record_to_be_added = {
        "id": id,
        "gate": gate,
        "qr_code": qr_code,
        "terminal": terminal,
        "booking_id": booking_id,
        "issued_at_dt": issued_at_dt,
        "boarding_time": boarding_time,
    }
    new_boarding_passes = models.BoardingPasses(**record_to_be_added)
    db.add(new_boarding_passes)
    db.commit()
    db.refresh(new_boarding_passes)
    boarding_passes_inserted_record = new_boarding_passes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boarding_passes_inserted_record": boarding_passes_inserted_record},
    }
    return res


async def put_boarding_passes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBoardingPassesId,
):
    id: Union[int, float] = raw_data.id
    booking_id: Union[int, float] = raw_data.booking_id
    qr_code: str = raw_data.qr_code
    gate: str = raw_data.gate
    terminal: str = raw_data.terminal
    boarding_time: str = convert_to_datetime(raw_data.boarding_time)
    issued_at_dt: str = convert_to_datetime(raw_data.issued_at_dt)

    query = db.query(models.BoardingPasses)
    query = query.filter(and_(models.BoardingPasses.id == id))
    boarding_passes_edited_record = query.first()

    if boarding_passes_edited_record:
        for key, value in {
            "id": id,
            "gate": gate,
            "qr_code": qr_code,
            "terminal": terminal,
            "booking_id": booking_id,
            "issued_at_dt": issued_at_dt,
            "boarding_time": boarding_time,
        }.items():
            setattr(boarding_passes_edited_record, key, value)

        db.commit()

        db.refresh(boarding_passes_edited_record)

        boarding_passes_edited_record = (
            boarding_passes_edited_record.to_dict()
            if hasattr(boarding_passes_edited_record, "to_dict")
            else vars(boarding_passes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boarding_passes_edited_record": boarding_passes_edited_record},
    }
    return res


async def delete_boarding_passes_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.BoardingPasses)
    query = query.filter(and_(models.BoardingPasses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        boarding_passes_deleted = record_to_delete.to_dict()
    else:
        boarding_passes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boarding_passes_deleted": boarding_passes_deleted},
    }
    return res


async def get_flights(request: Request, db: Session):

    query = db.query(models.Flights)

    flights_all = query.all()
    flights_all = (
        [new_data.to_dict() for new_data in flights_all] if flights_all else flights_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"flights_all": flights_all},
    }
    return res


async def get_flights_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Flights)
    query = query.filter(and_(models.Flights.id == id))

    flights_one = query.first()

    flights_one = (
        (
            flights_one.to_dict()
            if hasattr(flights_one, "to_dict")
            else vars(flights_one)
        )
        if flights_one
        else flights_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"flights_one": flights_one},
    }
    return res


async def post_flights(
    request: Request,
    db: Session,
    raw_data: schemas.PostFlights,
):
    id: Union[int, float] = raw_data.id
    flight_number: str = raw_data.flight_number
    origin_code: str = raw_data.origin_code
    destination_code: str = raw_data.destination_code
    departure_dt: str = convert_to_datetime(raw_data.departure_dt)
    arrival_dt: str = convert_to_datetime(raw_data.arrival_dt)
    aircraft_type_id: Union[int, float] = raw_data.aircraft_type_id
    total_seats: Union[int, float] = raw_data.total_seats
    available_seats_economy: Union[int, float] = raw_data.available_seats_economy
    available_seats_business: Union[int, float] = raw_data.available_seats_business
    available_seats_first: Union[int, float] = raw_data.available_seats_first
    status: str = raw_data.status
    gate: str = raw_data.gate
    terminal: str = raw_data.terminal
    base_price: float = raw_data.base_price
    base_price_business: float = raw_data.base_price_business
    base_price_first: float = raw_data.base_price_first
    delay_minutes: Union[int, float] = raw_data.delay_minutes
    delay_reason: str = raw_data.delay_reason
    estimated_departure_dt: str = convert_to_datetime(raw_data.estimated_departure_dt)

    record_to_be_added = {
        "id": id,
        "gate": gate,
        "status": status,
        "terminal": terminal,
        "arrival_dt": arrival_dt,
        "base_price": base_price,
        "origin_code": origin_code,
        "total_seats": total_seats,
        "delay_reason": delay_reason,
        "departure_dt": departure_dt,
        "delay_minutes": delay_minutes,
        "flight_number": flight_number,
        "aircraft_type_id": aircraft_type_id,
        "base_price_first": base_price_first,
        "destination_code": destination_code,
        "base_price_business": base_price_business,
        "available_seats_first": available_seats_first,
        "estimated_departure_dt": estimated_departure_dt,
        "available_seats_economy": available_seats_economy,
        "available_seats_business": available_seats_business,
    }
    new_flights = models.Flights(**record_to_be_added)
    db.add(new_flights)
    db.commit()
    db.refresh(new_flights)
    flights_inserted_record = new_flights.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"flights_inserted_record": flights_inserted_record},
    }
    return res


async def put_flights_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFlightsId,
):
    id: Union[int, float] = raw_data.id
    flight_number: str = raw_data.flight_number
    origin_code: str = raw_data.origin_code
    destination_code: str = raw_data.destination_code
    departure_dt: str = convert_to_datetime(raw_data.departure_dt)
    arrival_dt: str = convert_to_datetime(raw_data.arrival_dt)
    aircraft_type_id: Union[int, float] = raw_data.aircraft_type_id
    total_seats: Union[int, float] = raw_data.total_seats
    available_seats_economy: Union[int, float] = raw_data.available_seats_economy
    available_seats_business: Union[int, float] = raw_data.available_seats_business
    available_seats_first: Union[int, float] = raw_data.available_seats_first
    status: str = raw_data.status
    gate: str = raw_data.gate
    terminal: str = raw_data.terminal
    base_price: float = raw_data.base_price
    base_price_business: float = raw_data.base_price_business
    base_price_first: float = raw_data.base_price_first
    delay_minutes: Union[int, float] = raw_data.delay_minutes
    delay_reason: str = raw_data.delay_reason
    estimated_departure_dt: str = convert_to_datetime(raw_data.estimated_departure_dt)

    query = db.query(models.Flights)
    query = query.filter(and_(models.Flights.id == id))
    flights_edited_record = query.first()

    if flights_edited_record:
        for key, value in {
            "id": id,
            "gate": gate,
            "status": status,
            "terminal": terminal,
            "arrival_dt": arrival_dt,
            "base_price": base_price,
            "origin_code": origin_code,
            "total_seats": total_seats,
            "delay_reason": delay_reason,
            "departure_dt": departure_dt,
            "delay_minutes": delay_minutes,
            "flight_number": flight_number,
            "aircraft_type_id": aircraft_type_id,
            "base_price_first": base_price_first,
            "destination_code": destination_code,
            "base_price_business": base_price_business,
            "available_seats_first": available_seats_first,
            "estimated_departure_dt": estimated_departure_dt,
            "available_seats_economy": available_seats_economy,
            "available_seats_business": available_seats_business,
        }.items():
            setattr(flights_edited_record, key, value)

        db.commit()

        db.refresh(flights_edited_record)

        flights_edited_record = (
            flights_edited_record.to_dict()
            if hasattr(flights_edited_record, "to_dict")
            else vars(flights_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"flights_edited_record": flights_edited_record},
    }
    return res


async def delete_flights_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Flights)
    query = query.filter(and_(models.Flights.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        flights_deleted = record_to_delete.to_dict()
    else:
        flights_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"flights_deleted": flights_deleted},
    }
    return res


async def get_promotions(request: Request, db: Session):

    query = db.query(models.Promotions)

    promotions_all = query.all()
    promotions_all = (
        [new_data.to_dict() for new_data in promotions_all]
        if promotions_all
        else promotions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotions_all": promotions_all},
    }
    return res


async def get_promotions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Promotions)
    query = query.filter(and_(models.Promotions.id == id))

    promotions_one = query.first()

    promotions_one = (
        (
            promotions_one.to_dict()
            if hasattr(promotions_one, "to_dict")
            else vars(promotions_one)
        )
        if promotions_one
        else promotions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotions_one": promotions_one},
    }
    return res


async def post_promotions(
    request: Request,
    db: Session,
    raw_data: schemas.PostPromotions,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    description: str = raw_data.description
    promo_code: str = raw_data.promo_code
    discount_type: str = raw_data.discount_type
    discount_value: float = raw_data.discount_value
    min_booking_amount: float = raw_data.min_booking_amount
    applicable_cabin_class: str = raw_data.applicable_cabin_class
    origin_code: str = raw_data.origin_code
    destination_code: str = raw_data.destination_code
    min_tier_required: str = raw_data.min_tier_required
    valid_from: str = raw_data.valid_from
    valid_until: str = raw_data.valid_until
    max_uses: Union[int, float] = raw_data.max_uses
    current_uses: Union[int, float] = raw_data.current_uses
    is_active: Union[int, float] = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "title": title,
        "max_uses": max_uses,
        "is_active": is_active,
        "created_at": created_at,
        "promo_code": promo_code,
        "valid_from": valid_from,
        "description": description,
        "origin_code": origin_code,
        "valid_until": valid_until,
        "current_uses": current_uses,
        "discount_type": discount_type,
        "discount_value": discount_value,
        "destination_code": destination_code,
        "min_tier_required": min_tier_required,
        "min_booking_amount": min_booking_amount,
        "applicable_cabin_class": applicable_cabin_class,
    }
    new_promotions = models.Promotions(**record_to_be_added)
    db.add(new_promotions)
    db.commit()
    db.refresh(new_promotions)
    promotions_inserted_record = new_promotions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotions_inserted_record": promotions_inserted_record},
    }
    return res


async def put_promotions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPromotionsId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    description: str = raw_data.description
    promo_code: str = raw_data.promo_code
    discount_type: str = raw_data.discount_type
    discount_value: float = raw_data.discount_value
    min_booking_amount: float = raw_data.min_booking_amount
    applicable_cabin_class: str = raw_data.applicable_cabin_class
    origin_code: str = raw_data.origin_code
    destination_code: str = raw_data.destination_code
    min_tier_required: str = raw_data.min_tier_required
    valid_from: str = raw_data.valid_from
    valid_until: str = raw_data.valid_until
    max_uses: Union[int, float] = raw_data.max_uses
    current_uses: Union[int, float] = raw_data.current_uses
    is_active: Union[int, float] = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Promotions)
    query = query.filter(and_(models.Promotions.id == id))
    promotions_edited_record = query.first()

    if promotions_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "max_uses": max_uses,
            "is_active": is_active,
            "created_at": created_at,
            "promo_code": promo_code,
            "valid_from": valid_from,
            "description": description,
            "origin_code": origin_code,
            "valid_until": valid_until,
            "current_uses": current_uses,
            "discount_type": discount_type,
            "discount_value": discount_value,
            "destination_code": destination_code,
            "min_tier_required": min_tier_required,
            "min_booking_amount": min_booking_amount,
            "applicable_cabin_class": applicable_cabin_class,
        }.items():
            setattr(promotions_edited_record, key, value)

        db.commit()

        db.refresh(promotions_edited_record)

        promotions_edited_record = (
            promotions_edited_record.to_dict()
            if hasattr(promotions_edited_record, "to_dict")
            else vars(promotions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotions_edited_record": promotions_edited_record},
    }
    return res


async def get_miles_transactions(request: Request, db: Session):

    query = db.query(models.MilesTransactions)

    miles_transactions_all = query.all()
    miles_transactions_all = (
        [new_data.to_dict() for new_data in miles_transactions_all]
        if miles_transactions_all
        else miles_transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"miles_transactions_all": miles_transactions_all},
    }
    return res


async def get_miles_transactions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MilesTransactions)
    query = query.filter(and_(models.MilesTransactions.id == id))

    miles_transactions_one = query.first()

    miles_transactions_one = (
        (
            miles_transactions_one.to_dict()
            if hasattr(miles_transactions_one, "to_dict")
            else vars(miles_transactions_one)
        )
        if miles_transactions_one
        else miles_transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"miles_transactions_one": miles_transactions_one},
    }
    return res


async def post_miles_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostMilesTransactions,
):
    id: Union[int, float] = raw_data.id
    loyalty_account_id: Union[int, float] = raw_data.loyalty_account_id
    booking_id: Union[int, float] = raw_data.booking_id
    transaction_type: str = raw_data.transaction_type
    miles_amount: Union[int, float] = raw_data.miles_amount
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "booking_id": booking_id,
        "created_at": created_at,
        "description": description,
        "miles_amount": miles_amount,
        "transaction_type": transaction_type,
        "loyalty_account_id": loyalty_account_id,
    }
    new_miles_transactions = models.MilesTransactions(**record_to_be_added)
    db.add(new_miles_transactions)
    db.commit()
    db.refresh(new_miles_transactions)
    miles_transactions_inserted_record = new_miles_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "miles_transactions_inserted_record": miles_transactions_inserted_record
        },
    }
    return res


async def put_miles_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMilesTransactionsId,
):
    id: Union[int, float] = raw_data.id
    loyalty_account_id: Union[int, float] = raw_data.loyalty_account_id
    booking_id: Union[int, float] = raw_data.booking_id
    transaction_type: str = raw_data.transaction_type
    miles_amount: Union[int, float] = raw_data.miles_amount
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.MilesTransactions)
    query = query.filter(and_(models.MilesTransactions.id == id))
    miles_transactions_edited_record = query.first()

    if miles_transactions_edited_record:
        for key, value in {
            "id": id,
            "booking_id": booking_id,
            "created_at": created_at,
            "description": description,
            "miles_amount": miles_amount,
            "transaction_type": transaction_type,
            "loyalty_account_id": loyalty_account_id,
        }.items():
            setattr(miles_transactions_edited_record, key, value)

        db.commit()

        db.refresh(miles_transactions_edited_record)

        miles_transactions_edited_record = (
            miles_transactions_edited_record.to_dict()
            if hasattr(miles_transactions_edited_record, "to_dict")
            else vars(miles_transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"miles_transactions_edited_record": miles_transactions_edited_record},
    }
    return res


async def delete_miles_transactions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MilesTransactions)
    query = query.filter(and_(models.MilesTransactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        miles_transactions_deleted = record_to_delete.to_dict()
    else:
        miles_transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"miles_transactions_deleted": miles_transactions_deleted},
    }
    return res


async def get_bookings(request: Request, db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def get_bookings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def post_bookings(
    request: Request,
    db: Session,
    raw_data: schemas.PostBookings,
):
    id: Union[int, float] = raw_data.id
    booking_reference: str = raw_data.booking_reference
    user_id: Union[int, float] = raw_data.user_id
    flight_id: Union[int, float] = raw_data.flight_id
    cabin_class: str = raw_data.cabin_class
    seat_number: str = raw_data.seat_number
    passenger_first_name: str = raw_data.passenger_first_name
    passenger_last_name: str = raw_data.passenger_last_name
    passenger_passport_number: str = raw_data.passenger_passport_number
    passenger_date_of_birth: str = raw_data.passenger_date_of_birth
    passenger_nationality: str = raw_data.passenger_nationality
    baggage_allowance_kg: Union[int, float] = raw_data.baggage_allowance_kg
    meal_preference: str = raw_data.meal_preference
    total_price: float = raw_data.total_price
    status: str = raw_data.status
    payment_status: str = raw_data.payment_status
    boarding_pass_issued: Union[int, float] = raw_data.boarding_pass_issued
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "id": id,
        "status": status,
        "user_id": user_id,
        "flight_id": flight_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "cabin_class": cabin_class,
        "seat_number": seat_number,
        "total_price": total_price,
        "payment_status": payment_status,
        "meal_preference": meal_preference,
        "booking_reference": booking_reference,
        "passenger_last_name": passenger_last_name,
        "baggage_allowance_kg": baggage_allowance_kg,
        "boarding_pass_issued": boarding_pass_issued,
        "passenger_first_name": passenger_first_name,
        "passenger_nationality": passenger_nationality,
        "passenger_date_of_birth": passenger_date_of_birth,
        "passenger_passport_number": passenger_passport_number,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def put_bookings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBookingsId,
):
    id: Union[int, float] = raw_data.id
    booking_reference: str = raw_data.booking_reference
    user_id: Union[int, float] = raw_data.user_id
    flight_id: Union[int, float] = raw_data.flight_id
    cabin_class: str = raw_data.cabin_class
    seat_number: str = raw_data.seat_number
    passenger_first_name: str = raw_data.passenger_first_name
    passenger_last_name: str = raw_data.passenger_last_name
    passenger_passport_number: str = raw_data.passenger_passport_number
    passenger_date_of_birth: str = raw_data.passenger_date_of_birth
    passenger_nationality: str = raw_data.passenger_nationality
    baggage_allowance_kg: Union[int, float] = raw_data.baggage_allowance_kg
    meal_preference: str = raw_data.meal_preference
    total_price: float = raw_data.total_price
    status: str = raw_data.status
    payment_status: str = raw_data.payment_status
    boarding_pass_issued: Union[int, float] = raw_data.boarding_pass_issued
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "flight_id": flight_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "cabin_class": cabin_class,
            "seat_number": seat_number,
            "total_price": total_price,
            "payment_status": payment_status,
            "meal_preference": meal_preference,
            "booking_reference": booking_reference,
            "passenger_last_name": passenger_last_name,
            "baggage_allowance_kg": baggage_allowance_kg,
            "boarding_pass_issued": boarding_pass_issued,
            "passenger_first_name": passenger_first_name,
            "passenger_nationality": passenger_nationality,
            "passenger_date_of_birth": passenger_date_of_birth,
            "passenger_passport_number": passenger_passport_number,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()

        db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res


async def put_loyalty_rewards_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLoyaltyRewardsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    reward_type: str = raw_data.reward_type
    miles_required: Union[int, float] = raw_data.miles_required
    min_tier: str = raw_data.min_tier
    is_active: Union[int, float] = raw_data.is_active
    valid_from: str = raw_data.valid_from
    valid_until: str = raw_data.valid_until

    query = db.query(models.LoyaltyRewards)
    query = query.filter(and_(models.LoyaltyRewards.id == id))
    loyalty_rewards_edited_record = query.first()

    if loyalty_rewards_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "min_tier": min_tier,
            "is_active": is_active,
            "valid_from": valid_from,
            "description": description,
            "reward_type": reward_type,
            "valid_until": valid_until,
            "miles_required": miles_required,
        }.items():
            setattr(loyalty_rewards_edited_record, key, value)

        db.commit()

        db.refresh(loyalty_rewards_edited_record)

        loyalty_rewards_edited_record = (
            loyalty_rewards_edited_record.to_dict()
            if hasattr(loyalty_rewards_edited_record, "to_dict")
            else vars(loyalty_rewards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loyalty_rewards_edited_record": loyalty_rewards_edited_record},
    }
    return res


async def delete_loyalty_rewards_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.LoyaltyRewards)
    query = query.filter(and_(models.LoyaltyRewards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loyalty_rewards_deleted = record_to_delete.to_dict()
    else:
        loyalty_rewards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loyalty_rewards_deleted": loyalty_rewards_deleted},
    }
    return res


async def delete_promotions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Promotions)
    query = query.filter(and_(models.Promotions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        promotions_deleted = record_to_delete.to_dict()
    else:
        promotions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"promotions_deleted": promotions_deleted},
    }
    return res


async def delete_operational_alerts_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.OperationalAlerts)
    query = query.filter(and_(models.OperationalAlerts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        operational_alerts_deleted = record_to_delete.to_dict()
    else:
        operational_alerts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"operational_alerts_deleted": operational_alerts_deleted},
    }
    return res


async def delete_loyalty_accounts_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.LoyaltyAccounts)
    query = query.filter(and_(models.LoyaltyAccounts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loyalty_accounts_deleted = record_to_delete.to_dict()
    else:
        loyalty_accounts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loyalty_accounts_deleted": loyalty_accounts_deleted},
    }
    return res


async def post_saved_payment_methods(
    request: Request,
    db: Session,
    raw_data: schemas.PostSavedPaymentMethods,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    payment_type: str = raw_data.payment_type
    card_last_four: str = raw_data.card_last_four
    card_brand: str = raw_data.card_brand
    card_expiry_month: Union[int, float] = raw_data.card_expiry_month
    card_expiry_year: Union[int, float] = raw_data.card_expiry_year
    billing_name: str = raw_data.billing_name
    is_default: Union[int, float] = raw_data.is_default
    token: str = raw_data.token
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "token": token,
        "user_id": user_id,
        "card_brand": card_brand,
        "created_at": created_at,
        "is_default": is_default,
        "billing_name": billing_name,
        "payment_type": payment_type,
        "card_last_four": card_last_four,
        "card_expiry_year": card_expiry_year,
        "card_expiry_month": card_expiry_month,
    }
    new_saved_payment_methods = models.SavedPaymentMethods(**record_to_be_added)
    db.add(new_saved_payment_methods)
    db.commit()
    db.refresh(new_saved_payment_methods)
    saved_payment_methods_inserted_record = new_saved_payment_methods.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "saved_payment_methods_inserted_record": saved_payment_methods_inserted_record
        },
    }
    return res


async def put_saved_payment_methods_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSavedPaymentMethodsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    payment_type: str = raw_data.payment_type
    card_last_four: str = raw_data.card_last_four
    card_brand: str = raw_data.card_brand
    card_expiry_month: Union[int, float] = raw_data.card_expiry_month
    card_expiry_year: Union[int, float] = raw_data.card_expiry_year
    billing_name: str = raw_data.billing_name
    is_default: Union[int, float] = raw_data.is_default
    token: str = raw_data.token
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.SavedPaymentMethods)
    query = query.filter(and_(models.SavedPaymentMethods.id == id))
    saved_payment_methods_edited_record = query.first()

    if saved_payment_methods_edited_record:
        for key, value in {
            "id": id,
            "token": token,
            "user_id": user_id,
            "card_brand": card_brand,
            "created_at": created_at,
            "is_default": is_default,
            "billing_name": billing_name,
            "payment_type": payment_type,
            "card_last_four": card_last_four,
            "card_expiry_year": card_expiry_year,
            "card_expiry_month": card_expiry_month,
        }.items():
            setattr(saved_payment_methods_edited_record, key, value)

        db.commit()

        db.refresh(saved_payment_methods_edited_record)

        saved_payment_methods_edited_record = (
            saved_payment_methods_edited_record.to_dict()
            if hasattr(saved_payment_methods_edited_record, "to_dict")
            else vars(saved_payment_methods_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "saved_payment_methods_edited_record": saved_payment_methods_edited_record
        },
    }
    return res


async def delete_saved_payment_methods_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.SavedPaymentMethods)
    query = query.filter(and_(models.SavedPaymentMethods.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        saved_payment_methods_deleted = record_to_delete.to_dict()
    else:
        saved_payment_methods_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_payment_methods_deleted": saved_payment_methods_deleted},
    }
    return res


async def get_saved_travelers(request: Request, db: Session):

    query = db.query(models.SavedTravelers)

    saved_travelers_all = query.all()
    saved_travelers_all = (
        [new_data.to_dict() for new_data in saved_travelers_all]
        if saved_travelers_all
        else saved_travelers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_travelers_all": saved_travelers_all},
    }
    return res


async def get_saved_travelers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.SavedTravelers)
    query = query.filter(and_(models.SavedTravelers.id == id))

    saved_travelers_one = query.first()

    saved_travelers_one = (
        (
            saved_travelers_one.to_dict()
            if hasattr(saved_travelers_one, "to_dict")
            else vars(saved_travelers_one)
        )
        if saved_travelers_one
        else saved_travelers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_travelers_one": saved_travelers_one},
    }
    return res


async def post_saved_travelers(
    request: Request,
    db: Session,
    raw_data: schemas.PostSavedTravelers,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    date_of_birth: str = raw_data.date_of_birth
    nationality: str = raw_data.nationality
    passport_number: str = raw_data.passport_number
    passport_expiry: str = convert_to_datetime(raw_data.passport_expiry)
    relationship: str = raw_data.relationship
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "user_id": user_id,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "nationality": nationality,
        "relationship": relationship,
        "date_of_birth": date_of_birth,
        "passport_expiry": passport_expiry,
        "passport_number": passport_number,
    }
    new_saved_travelers = models.SavedTravelers(**record_to_be_added)
    db.add(new_saved_travelers)
    db.commit()
    db.refresh(new_saved_travelers)
    saved_travelers_inserted_record = new_saved_travelers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_travelers_inserted_record": saved_travelers_inserted_record},
    }
    return res


async def put_saved_travelers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSavedTravelersId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    date_of_birth: str = raw_data.date_of_birth
    nationality: str = raw_data.nationality
    passport_number: str = raw_data.passport_number
    passport_expiry: str = convert_to_datetime(raw_data.passport_expiry)
    relationship: str = raw_data.relationship
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.SavedTravelers)
    query = query.filter(and_(models.SavedTravelers.id == id))
    saved_travelers_edited_record = query.first()

    if saved_travelers_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "nationality": nationality,
            "relationship": relationship,
            "date_of_birth": date_of_birth,
            "passport_expiry": passport_expiry,
            "passport_number": passport_number,
        }.items():
            setattr(saved_travelers_edited_record, key, value)

        db.commit()

        db.refresh(saved_travelers_edited_record)

        saved_travelers_edited_record = (
            saved_travelers_edited_record.to_dict()
            if hasattr(saved_travelers_edited_record, "to_dict")
            else vars(saved_travelers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_travelers_edited_record": saved_travelers_edited_record},
    }
    return res


async def delete_saved_travelers_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.SavedTravelers)
    query = query.filter(and_(models.SavedTravelers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        saved_travelers_deleted = record_to_delete.to_dict()
    else:
        saved_travelers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"saved_travelers_deleted": saved_travelers_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "id": id,
        "role": role,
        "email": email,
        "password": password,
        "created_at": created_at,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at": created_at,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_seats_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Seats)
    query = query.filter(and_(models.Seats.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        seats_deleted = record_to_delete.to_dict()
    else:
        seats_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"seats_deleted": seats_deleted},
    }
    return res
