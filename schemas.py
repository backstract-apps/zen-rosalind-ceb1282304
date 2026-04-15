from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AdminUsers(BaseModel):
    id: int
    user_id: int
    employee_id: Optional[str]=None
    department: Optional[str]=None
    access_level: str
    is_active: int
    created_at: Optional[str]=None


class ReadAdminUsers(BaseModel):
    id: int
    user_id: int
    employee_id: Optional[str]=None
    department: Optional[str]=None
    access_level: str
    is_active: int
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class AircraftTypes(BaseModel):
    id: int
    model: str
    total_seats: int
    economy_seats: int
    business_seats: int
    first_class_seats: int


class ReadAircraftTypes(BaseModel):
    id: int
    model: str
    total_seats: int
    economy_seats: int
    business_seats: int
    first_class_seats: int
    class Config:
        from_attributes = True


class Airports(BaseModel):
    id: int
    iata_code: str
    icao_code: Optional[str]=None
    name: str
    city: str
    country: str
    timezone: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None


class ReadAirports(BaseModel):
    id: int
    iata_code: str
    icao_code: Optional[str]=None
    name: str
    city: str
    country: str
    timezone: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    class Config:
        from_attributes = True


class AppUserAnalytics(BaseModel):
    id: int
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any


class ReadAppUserAnalytics(BaseModel):
    id: int
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any
    class Config:
        from_attributes = True


class BoardingPasses(BaseModel):
    id: int
    booking_id: int
    qr_code: str
    gate: Optional[str]=None
    terminal: Optional[str]=None
    boarding_time: Optional[str]=None
    issued_at_dt: Optional[str]=None


class ReadBoardingPasses(BaseModel):
    id: int
    booking_id: int
    qr_code: str
    gate: Optional[str]=None
    terminal: Optional[str]=None
    boarding_time: Optional[str]=None
    issued_at_dt: Optional[str]=None
    class Config:
        from_attributes = True


class BookingAncillaries(BaseModel):
    id: int
    booking_id: int
    ancillary_type: str
    description: Optional[str]=None
    quantity: int
    unit_price: float
    total_price: float


class ReadBookingAncillaries(BaseModel):
    id: int
    booking_id: int
    ancillary_type: str
    description: Optional[str]=None
    quantity: int
    unit_price: float
    total_price: float
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    id: int
    booking_reference: str
    user_id: int
    flight_id: int
    cabin_class: str
    seat_number: Optional[str]=None
    passenger_first_name: str
    passenger_last_name: str
    passenger_passport_number: Optional[str]=None
    passenger_date_of_birth: Optional[str]=None
    passenger_nationality: Optional[str]=None
    baggage_allowance_kg: int
    meal_preference: Optional[str]=None
    total_price: float
    status: str
    payment_status: str
    boarding_pass_issued: int
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadBookings(BaseModel):
    id: int
    booking_reference: str
    user_id: int
    flight_id: int
    cabin_class: str
    seat_number: Optional[str]=None
    passenger_first_name: str
    passenger_last_name: str
    passenger_passport_number: Optional[str]=None
    passenger_date_of_birth: Optional[str]=None
    passenger_nationality: Optional[str]=None
    baggage_allowance_kg: int
    meal_preference: Optional[str]=None
    total_price: float
    status: str
    payment_status: str
    boarding_pass_issued: int
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class FlightNotifications(BaseModel):
    id: int
    flight_id: int
    user_id: Optional[Union[int, float]]=None
    notification_type: str
    channel: str
    title: str
    message: str
    is_sent: int
    sent_at: Optional[str]=None
    created_at: Optional[str]=None


class ReadFlightNotifications(BaseModel):
    id: int
    flight_id: int
    user_id: Optional[Union[int, float]]=None
    notification_type: str
    channel: str
    title: str
    message: str
    is_sent: int
    sent_at: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Flights(BaseModel):
    id: int
    flight_number: str
    origin_code: str
    destination_code: str
    departure_dt: str
    arrival_dt: str
    aircraft_type_id: Optional[Union[int, float]]=None
    total_seats: int
    available_seats_economy: int
    available_seats_business: int
    available_seats_first: int
    status: str
    gate: Optional[str]=None
    terminal: Optional[str]=None
    base_price: float
    base_price_business: Optional[float]=None
    base_price_first: Optional[float]=None
    delay_minutes: Optional[Union[int, float]]=None
    delay_reason: Optional[str]=None
    estimated_departure_dt: Optional[str]=None


class ReadFlights(BaseModel):
    id: int
    flight_number: str
    origin_code: str
    destination_code: str
    departure_dt: str
    arrival_dt: str
    aircraft_type_id: Optional[Union[int, float]]=None
    total_seats: int
    available_seats_economy: int
    available_seats_business: int
    available_seats_first: int
    status: str
    gate: Optional[str]=None
    terminal: Optional[str]=None
    base_price: float
    base_price_business: Optional[float]=None
    base_price_first: Optional[float]=None
    delay_minutes: Optional[Union[int, float]]=None
    delay_reason: Optional[str]=None
    estimated_departure_dt: Optional[str]=None
    class Config:
        from_attributes = True


class LoyaltyAccounts(BaseModel):
    id: int
    user_id: int
    member_number: str
    tier: str
    miles_balance: int
    lifetime_miles: int
    tier_expiry_date: Optional[str]=None
    enrolled_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadLoyaltyAccounts(BaseModel):
    id: int
    user_id: int
    member_number: str
    tier: str
    miles_balance: int
    lifetime_miles: int
    tier_expiry_date: Optional[str]=None
    enrolled_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class LoyaltyRewards(BaseModel):
    id: int
    name: str
    description: Optional[str]=None
    reward_type: str
    miles_required: int
    min_tier: str
    is_active: int
    valid_from: Optional[str]=None
    valid_until: Optional[str]=None


class ReadLoyaltyRewards(BaseModel):
    id: int
    name: str
    description: Optional[str]=None
    reward_type: str
    miles_required: int
    min_tier: str
    is_active: int
    valid_from: Optional[str]=None
    valid_until: Optional[str]=None
    class Config:
        from_attributes = True


class MilesTransactions(BaseModel):
    id: int
    loyalty_account_id: int
    booking_id: Optional[Union[int, float]]=None
    transaction_type: str
    miles_amount: int
    description: Optional[str]=None
    created_at: Optional[str]=None


class ReadMilesTransactions(BaseModel):
    id: int
    loyalty_account_id: int
    booking_id: Optional[Union[int, float]]=None
    transaction_type: str
    miles_amount: int
    description: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class NotificationPreferences(BaseModel):
    id: int
    user_id: int
    email_flight_status: int
    email_booking_confirmation: int
    email_check_in_reminder: int
    email_promotions: int
    push_flight_status: int
    push_gate_changes: int
    push_boarding_call: int
    push_promotions: int
    sms_flight_status: int
    sms_check_in_reminder: int


class ReadNotificationPreferences(BaseModel):
    id: int
    user_id: int
    email_flight_status: int
    email_booking_confirmation: int
    email_check_in_reminder: int
    email_promotions: int
    push_flight_status: int
    push_gate_changes: int
    push_boarding_call: int
    push_promotions: int
    sms_flight_status: int
    sms_check_in_reminder: int
    class Config:
        from_attributes = True


class OperationalAlerts(BaseModel):
    id: int
    created_by_admin_id: Optional[Union[int, float]]=None
    flight_id: Optional[Union[int, float]]=None
    alert_type: str
    severity: str
    title: str
    message: str
    is_published: int
    published_at: Optional[str]=None
    expires_at: Optional[str]=None
    created_at: Optional[str]=None


class ReadOperationalAlerts(BaseModel):
    id: int
    created_by_admin_id: Optional[Union[int, float]]=None
    flight_id: Optional[Union[int, float]]=None
    alert_type: str
    severity: str
    title: str
    message: str
    is_published: int
    published_at: Optional[str]=None
    expires_at: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    id: int
    booking_id: int
    amount: float
    currency: str
    payment_method: str
    payment_provider: Optional[str]=None
    transaction_id: Optional[str]=None
    status: str
    paid_at: Optional[str]=None
    created_at: Optional[str]=None


class ReadPayments(BaseModel):
    id: int
    booking_id: int
    amount: float
    currency: str
    payment_method: str
    payment_provider: Optional[str]=None
    transaction_id: Optional[str]=None
    status: str
    paid_at: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class PriceCalendar(BaseModel):
    id: int
    origin_code: str
    destination_code: str
    travel_date: str
    cabin_class: str
    lowest_price: float
    seats_available: int
    updated_at: Optional[str]=None


class ReadPriceCalendar(BaseModel):
    id: int
    origin_code: str
    destination_code: str
    travel_date: str
    cabin_class: str
    lowest_price: float
    seats_available: int
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    id: int
    user_id: int
    first_name: str
    last_name: str
    phone: Optional[str]=None
    date_of_birth: Optional[str]=None
    nationality: Optional[str]=None
    passport_number: Optional[str]=None
    passport_expiry: Optional[str]=None
    miles_balance: int
    loyalty_tier: str


class ReadProfiles(BaseModel):
    id: int
    user_id: int
    first_name: str
    last_name: str
    phone: Optional[str]=None
    date_of_birth: Optional[str]=None
    nationality: Optional[str]=None
    passport_number: Optional[str]=None
    passport_expiry: Optional[str]=None
    miles_balance: int
    loyalty_tier: str
    class Config:
        from_attributes = True


class Promotions(BaseModel):
    id: int
    title: str
    description: Optional[str]=None
    promo_code: Optional[str]=None
    discount_type: str
    discount_value: float
    min_booking_amount: Optional[float]=None
    applicable_cabin_class: Optional[str]=None
    origin_code: Optional[str]=None
    destination_code: Optional[str]=None
    min_tier_required: Optional[str]=None
    valid_from: str
    valid_until: str
    max_uses: Optional[Union[int, float]]=None
    current_uses: int
    is_active: int
    created_at: Optional[str]=None


class ReadPromotions(BaseModel):
    id: int
    title: str
    description: Optional[str]=None
    promo_code: Optional[str]=None
    discount_type: str
    discount_value: float
    min_booking_amount: Optional[float]=None
    applicable_cabin_class: Optional[str]=None
    origin_code: Optional[str]=None
    destination_code: Optional[str]=None
    min_tier_required: Optional[str]=None
    valid_from: str
    valid_until: str
    max_uses: Optional[Union[int, float]]=None
    current_uses: int
    is_active: int
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Routes(BaseModel):
    id: int
    origin_code: str
    destination_code: str
    distance_km: Optional[Union[int, float]]=None
    typical_duration_minutes: Optional[Union[int, float]]=None
    is_active: int


class ReadRoutes(BaseModel):
    id: int
    origin_code: str
    destination_code: str
    distance_km: Optional[Union[int, float]]=None
    typical_duration_minutes: Optional[Union[int, float]]=None
    is_active: int
    class Config:
        from_attributes = True


class SavedPaymentMethods(BaseModel):
    id: int
    user_id: int
    payment_type: str
    card_last_four: Optional[str]=None
    card_brand: Optional[str]=None
    card_expiry_month: Optional[Union[int, float]]=None
    card_expiry_year: Optional[Union[int, float]]=None
    billing_name: Optional[str]=None
    is_default: int
    token: Optional[str]=None
    created_at: Optional[str]=None


class ReadSavedPaymentMethods(BaseModel):
    id: int
    user_id: int
    payment_type: str
    card_last_four: Optional[str]=None
    card_brand: Optional[str]=None
    card_expiry_month: Optional[Union[int, float]]=None
    card_expiry_year: Optional[Union[int, float]]=None
    billing_name: Optional[str]=None
    is_default: int
    token: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class SavedTravelers(BaseModel):
    id: int
    user_id: int
    first_name: str
    last_name: str
    date_of_birth: Optional[str]=None
    nationality: Optional[str]=None
    passport_number: Optional[str]=None
    passport_expiry: Optional[str]=None
    relationship: Optional[str]=None
    created_at: Optional[str]=None


class ReadSavedTravelers(BaseModel):
    id: int
    user_id: int
    first_name: str
    last_name: str
    date_of_birth: Optional[str]=None
    nationality: Optional[str]=None
    passport_number: Optional[str]=None
    passport_expiry: Optional[str]=None
    relationship: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Seats(BaseModel):
    id: int
    flight_id: int
    seat_number: str
    cabin_class: str
    is_available: int
    is_extra_legroom: int
    is_window: int
    is_aisle: int
    price_surcharge: float


class ReadSeats(BaseModel):
    id: int
    flight_id: int
    seat_number: str
    cabin_class: str
    is_available: int
    is_extra_legroom: int
    is_window: int
    is_aisle: int
    price_surcharge: float
    class Config:
        from_attributes = True


class Users(BaseModel):
    id: int
    email: str
    password: str
    role: str
    created_at: Optional[str]=None


class ReadUsers(BaseModel):
    id: int
    email: str
    password: str
    role: str
    created_at: Optional[str]=None
    class Config:
        from_attributes = True




class PostLoyaltyRewards(BaseModel):
    id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    reward_type: str = Field(..., max_length=50)
    miles_required: Union[int, float] = Field(...)
    min_tier: str = Field(..., max_length=20)
    is_active: Union[int, float] = Field(...)
    valid_from: Optional[str]=None
    valid_until: Optional[str]=None

    class Config:
        from_attributes = True



class PostFlightNotifications(BaseModel):
    id: Union[int, float] = Field(...)
    flight_id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    notification_type: str = Field(..., max_length=50)
    channel: str = Field(..., max_length=20)
    title: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    is_sent: Union[int, float] = Field(...)
    sent_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFlightNotificationsId(BaseModel):
    id: Union[int, float] = Field(...)
    flight_id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    notification_type: str = Field(..., max_length=50)
    channel: str = Field(..., max_length=20)
    title: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    is_sent: Union[int, float] = Field(...)
    sent_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPriceCalendar(BaseModel):
    id: Union[int, float] = Field(...)
    origin_code: str = Field(..., max_length=10)
    destination_code: str = Field(..., max_length=10)
    travel_date: str = Field(..., max_length=100)
    cabin_class: str = Field(..., max_length=20)
    lowest_price: Any = Field(...)
    seats_available: Union[int, float] = Field(...)
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoutes(BaseModel):
    id: Union[int, float] = Field(...)
    origin_code: str = Field(..., max_length=10)
    destination_code: str = Field(..., max_length=10)
    distance_km: Optional[Union[int, float]]=None
    typical_duration_minutes: Optional[Union[int, float]]=None
    is_active: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutRoutesId(BaseModel):
    id: Union[int, float] = Field(...)
    origin_code: str = Field(..., max_length=10)
    destination_code: str = Field(..., max_length=10)
    distance_km: Optional[Union[int, float]]=None
    typical_duration_minutes: Optional[Union[int, float]]=None
    is_active: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostAircraftTypes(BaseModel):
    id: Union[int, float] = Field(...)
    model: str = Field(..., max_length=100)
    total_seats: Union[int, float] = Field(...)
    economy_seats: Union[int, float] = Field(...)
    business_seats: Union[int, float] = Field(...)
    first_class_seats: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutAircraftTypesId(BaseModel):
    id: Union[int, float] = Field(...)
    model: str = Field(..., max_length=100)
    total_seats: Union[int, float] = Field(...)
    economy_seats: Union[int, float] = Field(...)
    business_seats: Union[int, float] = Field(...)
    first_class_seats: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostAirports(BaseModel):
    id: Union[int, float] = Field(...)
    iata_code: str = Field(..., max_length=10)
    icao_code: Optional[str]=None
    name: str = Field(..., max_length=255)
    city: str = Field(..., max_length=100)
    country: str = Field(..., max_length=100)
    timezone: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None

    class Config:
        from_attributes = True



class PutAirportsId(BaseModel):
    id: Union[int, float] = Field(...)
    iata_code: str = Field(..., max_length=10)
    icao_code: Optional[str]=None
    name: str = Field(..., max_length=255)
    city: str = Field(..., max_length=100)
    country: str = Field(..., max_length=100)
    timezone: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    phone: Optional[str]=None
    date_of_birth: Optional[str]=None
    nationality: Optional[str]=None
    passport_number: Optional[str]=None
    passport_expiry: Optional[str]=None
    miles_balance: Union[int, float] = Field(...)
    loyalty_tier: str = Field(..., max_length=20)

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    phone: Optional[str]=None
    date_of_birth: Optional[str]=None
    nationality: Optional[str]=None
    passport_number: Optional[str]=None
    passport_expiry: Optional[str]=None
    miles_balance: Union[int, float] = Field(...)
    loyalty_tier: str = Field(..., max_length=20)

    class Config:
        from_attributes = True



class PostNotificationPreferences(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    email_flight_status: Union[int, float] = Field(...)
    email_booking_confirmation: Union[int, float] = Field(...)
    email_check_in_reminder: Union[int, float] = Field(...)
    email_promotions: Union[int, float] = Field(...)
    push_flight_status: Union[int, float] = Field(...)
    push_gate_changes: Union[int, float] = Field(...)
    push_boarding_call: Union[int, float] = Field(...)
    push_promotions: Union[int, float] = Field(...)
    sms_flight_status: Union[int, float] = Field(...)
    sms_check_in_reminder: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutNotificationPreferencesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    email_flight_status: Union[int, float] = Field(...)
    email_booking_confirmation: Union[int, float] = Field(...)
    email_check_in_reminder: Union[int, float] = Field(...)
    email_promotions: Union[int, float] = Field(...)
    push_flight_status: Union[int, float] = Field(...)
    push_gate_changes: Union[int, float] = Field(...)
    push_boarding_call: Union[int, float] = Field(...)
    push_promotions: Union[int, float] = Field(...)
    sms_flight_status: Union[int, float] = Field(...)
    sms_check_in_reminder: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostBookingAncillaries(BaseModel):
    id: Union[int, float] = Field(...)
    booking_id: Union[int, float] = Field(...)
    ancillary_type: str = Field(..., max_length=50)
    description: Optional[str]=None
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    total_price: Any = Field(...)

    class Config:
        from_attributes = True



class PutBookingAncillariesId(BaseModel):
    id: Union[int, float] = Field(...)
    booking_id: Union[int, float] = Field(...)
    ancillary_type: str = Field(..., max_length=50)
    description: Optional[str]=None
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    total_price: Any = Field(...)

    class Config:
        from_attributes = True



class PostAdminUsers(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    employee_id: Optional[str]=None
    department: Optional[str]=None
    access_level: str = Field(..., max_length=20)
    is_active: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    employee_id: Optional[str]=None
    department: Optional[str]=None
    access_level: str = Field(..., max_length=20)
    is_active: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppUserAnalytics(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: str = Field(..., max_length=100)
    action: str = Field(..., max_length=100)
    version: Optional[str]=None
    timestamp: str = Field(..., max_length=100)
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutAppUserAnalyticsId(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: str = Field(..., max_length=100)
    action: str = Field(..., max_length=100)
    version: Optional[str]=None
    timestamp: str = Field(..., max_length=100)
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutPriceCalendarId(BaseModel):
    id: Union[int, float] = Field(...)
    origin_code: str = Field(..., max_length=10)
    destination_code: str = Field(..., max_length=10)
    travel_date: str = Field(..., max_length=100)
    cabin_class: str = Field(..., max_length=20)
    lowest_price: Any = Field(...)
    seats_available: Union[int, float] = Field(...)
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSeats(BaseModel):
    id: Union[int, float] = Field(...)
    flight_id: Union[int, float] = Field(...)
    seat_number: str = Field(..., max_length=10)
    cabin_class: str = Field(..., max_length=20)
    is_available: Union[int, float] = Field(...)
    is_extra_legroom: Union[int, float] = Field(...)
    is_window: Union[int, float] = Field(...)
    is_aisle: Union[int, float] = Field(...)
    price_surcharge: Any = Field(...)

    class Config:
        from_attributes = True



class PutSeatsId(BaseModel):
    id: Union[int, float] = Field(...)
    flight_id: Union[int, float] = Field(...)
    seat_number: str = Field(..., max_length=10)
    cabin_class: str = Field(..., max_length=20)
    is_available: Union[int, float] = Field(...)
    is_extra_legroom: Union[int, float] = Field(...)
    is_window: Union[int, float] = Field(...)
    is_aisle: Union[int, float] = Field(...)
    price_surcharge: Any = Field(...)

    class Config:
        from_attributes = True



class PostLoyaltyAccounts(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    member_number: str = Field(..., max_length=50)
    tier: str = Field(..., max_length=20)
    miles_balance: Union[int, float] = Field(...)
    lifetime_miles: Union[int, float] = Field(...)
    tier_expiry_date: Optional[str]=None
    enrolled_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLoyaltyAccountsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    member_number: str = Field(..., max_length=50)
    tier: str = Field(..., max_length=20)
    miles_balance: Union[int, float] = Field(...)
    lifetime_miles: Union[int, float] = Field(...)
    tier_expiry_date: Optional[str]=None
    enrolled_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    id: Union[int, float] = Field(...)
    booking_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    currency: str = Field(..., max_length=10)
    payment_method: str = Field(..., max_length=50)
    payment_provider: Optional[str]=None
    transaction_id: Optional[str]=None
    status: str = Field(..., max_length=20)
    paid_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Union[int, float] = Field(...)
    booking_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    currency: str = Field(..., max_length=10)
    payment_method: str = Field(..., max_length=50)
    payment_provider: Optional[str]=None
    transaction_id: Optional[str]=None
    status: str = Field(..., max_length=20)
    paid_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostOperationalAlerts(BaseModel):
    id: Union[int, float] = Field(...)
    created_by_admin_id: Optional[Union[int, float]]=None
    flight_id: Optional[Union[int, float]]=None
    alert_type: str = Field(..., max_length=50)
    severity: str = Field(..., max_length=20)
    title: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    is_published: Union[int, float] = Field(...)
    published_at: Optional[str]=None
    expires_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOperationalAlertsId(BaseModel):
    id: Union[int, float] = Field(...)
    created_by_admin_id: Optional[Union[int, float]]=None
    flight_id: Optional[Union[int, float]]=None
    alert_type: str = Field(..., max_length=50)
    severity: str = Field(..., max_length=20)
    title: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    is_published: Union[int, float] = Field(...)
    published_at: Optional[str]=None
    expires_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBoardingPasses(BaseModel):
    id: Union[int, float] = Field(...)
    booking_id: Union[int, float] = Field(...)
    qr_code: str = Field(..., max_length=100)
    gate: Optional[str]=None
    terminal: Optional[str]=None
    boarding_time: Optional[str]=None
    issued_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBoardingPassesId(BaseModel):
    id: Union[int, float] = Field(...)
    booking_id: Union[int, float] = Field(...)
    qr_code: str = Field(..., max_length=100)
    gate: Optional[str]=None
    terminal: Optional[str]=None
    boarding_time: Optional[str]=None
    issued_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFlights(BaseModel):
    id: Union[int, float] = Field(...)
    flight_number: str = Field(..., max_length=20)
    origin_code: str = Field(..., max_length=10)
    destination_code: str = Field(..., max_length=10)
    departure_dt: str = Field(..., max_length=100)
    arrival_dt: str = Field(..., max_length=100)
    aircraft_type_id: Optional[Union[int, float]]=None
    total_seats: Union[int, float] = Field(...)
    available_seats_economy: Union[int, float] = Field(...)
    available_seats_business: Union[int, float] = Field(...)
    available_seats_first: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    gate: Optional[str]=None
    terminal: Optional[str]=None
    base_price: Any = Field(...)
    base_price_business: Optional[Any]=None
    base_price_first: Optional[Any]=None
    delay_minutes: Optional[Union[int, float]]=None
    delay_reason: Optional[str]=None
    estimated_departure_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFlightsId(BaseModel):
    id: Union[int, float] = Field(...)
    flight_number: str = Field(..., max_length=20)
    origin_code: str = Field(..., max_length=10)
    destination_code: str = Field(..., max_length=10)
    departure_dt: str = Field(..., max_length=100)
    arrival_dt: str = Field(..., max_length=100)
    aircraft_type_id: Optional[Union[int, float]]=None
    total_seats: Union[int, float] = Field(...)
    available_seats_economy: Union[int, float] = Field(...)
    available_seats_business: Union[int, float] = Field(...)
    available_seats_first: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    gate: Optional[str]=None
    terminal: Optional[str]=None
    base_price: Any = Field(...)
    base_price_business: Optional[Any]=None
    base_price_first: Optional[Any]=None
    delay_minutes: Optional[Union[int, float]]=None
    delay_reason: Optional[str]=None
    estimated_departure_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPromotions(BaseModel):
    id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    promo_code: Optional[str]=None
    discount_type: str = Field(..., max_length=20)
    discount_value: Any = Field(...)
    min_booking_amount: Optional[Any]=None
    applicable_cabin_class: Optional[str]=None
    origin_code: Optional[str]=None
    destination_code: Optional[str]=None
    min_tier_required: Optional[str]=None
    valid_from: str = Field(..., max_length=100)
    valid_until: str = Field(..., max_length=100)
    max_uses: Optional[Union[int, float]]=None
    current_uses: Union[int, float] = Field(...)
    is_active: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPromotionsId(BaseModel):
    id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    promo_code: Optional[str]=None
    discount_type: str = Field(..., max_length=20)
    discount_value: Any = Field(...)
    min_booking_amount: Optional[Any]=None
    applicable_cabin_class: Optional[str]=None
    origin_code: Optional[str]=None
    destination_code: Optional[str]=None
    min_tier_required: Optional[str]=None
    valid_from: str = Field(..., max_length=100)
    valid_until: str = Field(..., max_length=100)
    max_uses: Optional[Union[int, float]]=None
    current_uses: Union[int, float] = Field(...)
    is_active: Union[int, float] = Field(...)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMilesTransactions(BaseModel):
    id: Union[int, float] = Field(...)
    loyalty_account_id: Union[int, float] = Field(...)
    booking_id: Optional[Union[int, float]]=None
    transaction_type: str = Field(..., max_length=20)
    miles_amount: Union[int, float] = Field(...)
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMilesTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    loyalty_account_id: Union[int, float] = Field(...)
    booking_id: Optional[Union[int, float]]=None
    transaction_type: str = Field(..., max_length=20)
    miles_amount: Union[int, float] = Field(...)
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    id: Union[int, float] = Field(...)
    booking_reference: str = Field(..., max_length=10)
    user_id: Union[int, float] = Field(...)
    flight_id: Union[int, float] = Field(...)
    cabin_class: str = Field(..., max_length=20)
    seat_number: Optional[str]=None
    passenger_first_name: str = Field(..., max_length=100)
    passenger_last_name: str = Field(..., max_length=100)
    passenger_passport_number: Optional[str]=None
    passenger_date_of_birth: Optional[str]=None
    passenger_nationality: Optional[str]=None
    baggage_allowance_kg: Union[int, float] = Field(...)
    meal_preference: Optional[str]=None
    total_price: Any = Field(...)
    status: str = Field(..., max_length=20)
    payment_status: str = Field(..., max_length=20)
    boarding_pass_issued: Union[int, float] = Field(...)
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: Union[int, float] = Field(...)
    booking_reference: str = Field(..., max_length=10)
    user_id: Union[int, float] = Field(...)
    flight_id: Union[int, float] = Field(...)
    cabin_class: str = Field(..., max_length=20)
    seat_number: Optional[str]=None
    passenger_first_name: str = Field(..., max_length=100)
    passenger_last_name: str = Field(..., max_length=100)
    passenger_passport_number: Optional[str]=None
    passenger_date_of_birth: Optional[str]=None
    passenger_nationality: Optional[str]=None
    baggage_allowance_kg: Union[int, float] = Field(...)
    meal_preference: Optional[str]=None
    total_price: Any = Field(...)
    status: str = Field(..., max_length=20)
    payment_status: str = Field(..., max_length=20)
    boarding_pass_issued: Union[int, float] = Field(...)
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLoyaltyRewardsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    reward_type: str = Field(..., max_length=50)
    miles_required: Union[int, float] = Field(...)
    min_tier: str = Field(..., max_length=20)
    is_active: Union[int, float] = Field(...)
    valid_from: Optional[str]=None
    valid_until: Optional[str]=None

    class Config:
        from_attributes = True



class PostSavedPaymentMethods(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    payment_type: str = Field(..., max_length=50)
    card_last_four: Optional[str]=None
    card_brand: Optional[str]=None
    card_expiry_month: Optional[Union[int, float]]=None
    card_expiry_year: Optional[Union[int, float]]=None
    billing_name: Optional[str]=None
    is_default: Union[int, float] = Field(...)
    token: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSavedPaymentMethodsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    payment_type: str = Field(..., max_length=50)
    card_last_four: Optional[str]=None
    card_brand: Optional[str]=None
    card_expiry_month: Optional[Union[int, float]]=None
    card_expiry_year: Optional[Union[int, float]]=None
    billing_name: Optional[str]=None
    is_default: Union[int, float] = Field(...)
    token: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSavedTravelers(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    date_of_birth: Optional[str]=None
    nationality: Optional[str]=None
    passport_number: Optional[str]=None
    passport_expiry: Optional[str]=None
    relationship: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSavedTravelersId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    first_name: str = Field(..., max_length=100)
    last_name: str = Field(..., max_length=100)
    date_of_birth: Optional[str]=None
    nationality: Optional[str]=None
    passport_number: Optional[str]=None
    passport_expiry: Optional[str]=None
    relationship: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    role: str = Field(..., max_length=20)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    role: str = Field(..., max_length=20)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetLoyaltyRewardsIdQueryParams(BaseModel):
    """Query parameter validation for get_loyalty_rewards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFlightNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_flight_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFlightNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_flight_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPriceCalendarIdQueryParams(BaseModel):
    """Query parameter validation for get_price_calendar_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRoutesIdQueryParams(BaseModel):
    """Query parameter validation for get_routes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRoutesIdQueryParams(BaseModel):
    """Query parameter validation for delete_routes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAircraftTypesIdQueryParams(BaseModel):
    """Query parameter validation for get_aircraft_types_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAircraftTypesIdQueryParams(BaseModel):
    """Query parameter validation for delete_aircraft_types_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAirportsIdQueryParams(BaseModel):
    """Query parameter validation for get_airports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAirportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_airports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for get_notification_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingAncillariesIdQueryParams(BaseModel):
    """Query parameter validation for get_booking_ancillaries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingAncillariesIdQueryParams(BaseModel):
    """Query parameter validation for delete_booking_ancillaries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppUserAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for get_app_user_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePriceCalendarIdQueryParams(BaseModel):
    """Query parameter validation for delete_price_calendar_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSavedPaymentMethodsIdQueryParams(BaseModel):
    """Query parameter validation for get_saved_payment_methods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for delete_notification_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppUserAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for delete_app_user_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSeatsIdQueryParams(BaseModel):
    """Query parameter validation for get_seats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLoyaltyAccountsIdQueryParams(BaseModel):
    """Query parameter validation for get_loyalty_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOperationalAlertsIdQueryParams(BaseModel):
    """Query parameter validation for get_operational_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBoardingPassesIdQueryParams(BaseModel):
    """Query parameter validation for get_boarding_passes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBoardingPassesIdQueryParams(BaseModel):
    """Query parameter validation for delete_boarding_passes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFlightsIdQueryParams(BaseModel):
    """Query parameter validation for get_flights_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFlightsIdQueryParams(BaseModel):
    """Query parameter validation for delete_flights_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPromotionsIdQueryParams(BaseModel):
    """Query parameter validation for get_promotions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMilesTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_miles_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMilesTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_miles_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLoyaltyRewardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_loyalty_rewards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePromotionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_promotions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOperationalAlertsIdQueryParams(BaseModel):
    """Query parameter validation for delete_operational_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLoyaltyAccountsIdQueryParams(BaseModel):
    """Query parameter validation for delete_loyalty_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSavedPaymentMethodsIdQueryParams(BaseModel):
    """Query parameter validation for delete_saved_payment_methods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSavedTravelersIdQueryParams(BaseModel):
    """Query parameter validation for get_saved_travelers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSavedTravelersIdQueryParams(BaseModel):
    """Query parameter validation for delete_saved_travelers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSeatsIdQueryParams(BaseModel):
    """Query parameter validation for delete_seats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
