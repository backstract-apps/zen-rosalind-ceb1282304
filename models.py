from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class AdminUsers(Base):
    __tablename__ = "admin_users"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    employee_id = Column(String, nullable=True)
    department = Column(String, nullable=True)
    access_level = Column(String)
    is_active = Column(Integer)
    created_at = Column(String, nullable=True)


class AircraftTypes(Base):
    __tablename__ = "aircraft_types"

    id = Column(Integer, primary_key=True)
    model = Column(String)
    total_seats = Column(Integer)
    economy_seats = Column(Integer)
    business_seats = Column(Integer)
    first_class_seats = Column(Integer)


class Airports(Base):
    __tablename__ = "airports"

    id = Column(Integer, primary_key=True)
    iata_code = Column(String)
    icao_code = Column(String, nullable=True)
    name = Column(String)
    city = Column(String)
    country = Column(String)
    timezone = Column(String, nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)


class AppUserAnalytics(Base):
    __tablename__ = "app_user_analytics"

    id = Column(Integer, primary_key=True)
    session_id = Column(String)
    action = Column(String)
    version = Column(String, nullable=True)
    timestamp = Column(DateTime, server_default=text_sql("now()"))
    user_agent = Column(String, nullable=True)
    locale = Column(String, nullable=True)
    location = Column(String, nullable=True)
    referrer = Column(String, nullable=True)
    pathname = Column(String, nullable=True)
    href = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=text_sql("now()"))


class BoardingPasses(Base):
    __tablename__ = "boarding_passes"

    id = Column(Integer, primary_key=True)
    booking_id = Column(Integer)
    qr_code = Column(String)
    gate = Column(String, nullable=True)
    terminal = Column(String, nullable=True)
    boarding_time = Column(String, nullable=True)
    issued_at_dt = Column(String, nullable=True)


class BookingAncillaries(Base):
    __tablename__ = "booking_ancillaries"

    id = Column(Integer, primary_key=True)
    booking_id = Column(Integer)
    ancillary_type = Column(String)
    description = Column(String, nullable=True)
    quantity = Column(Integer)
    unit_price = Column(Float)
    total_price = Column(Float)


class Bookings(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True)
    booking_reference = Column(String)
    user_id = Column(Integer)
    flight_id = Column(Integer)
    cabin_class = Column(String)
    seat_number = Column(String, nullable=True)
    passenger_first_name = Column(String)
    passenger_last_name = Column(String)
    passenger_passport_number = Column(String, nullable=True)
    passenger_date_of_birth = Column(String, nullable=True)
    passenger_nationality = Column(String, nullable=True)
    baggage_allowance_kg = Column(Integer)
    meal_preference = Column(String, nullable=True)
    total_price = Column(Float)
    status = Column(String)
    payment_status = Column(String)
    boarding_pass_issued = Column(Integer)
    created_at = Column(String, nullable=True)
    updated_at = Column(String, nullable=True)


class FlightNotifications(Base):
    __tablename__ = "flight_notifications"

    id = Column(Integer, primary_key=True)
    flight_id = Column(Integer)
    user_id = Column(Integer, nullable=True)
    notification_type = Column(String)
    channel = Column(String)
    title = Column(String)
    message = Column(String)
    is_sent = Column(Integer)
    sent_at = Column(String, nullable=True)
    created_at = Column(String, nullable=True)


class Flights(Base):
    __tablename__ = "flights"

    id = Column(Integer, primary_key=True)
    flight_number = Column(String)
    origin_code = Column(String)
    destination_code = Column(String)
    departure_dt = Column(String)
    arrival_dt = Column(String)
    aircraft_type_id = Column(Integer, nullable=True)
    total_seats = Column(Integer)
    available_seats_economy = Column(Integer)
    available_seats_business = Column(Integer)
    available_seats_first = Column(Integer)
    status = Column(String)
    gate = Column(String, nullable=True)
    terminal = Column(String, nullable=True)
    base_price = Column(Float)
    base_price_business = Column(Float, nullable=True)
    base_price_first = Column(Float, nullable=True)
    delay_minutes = Column(Integer, nullable=True)
    delay_reason = Column(String, nullable=True)
    estimated_departure_dt = Column(String, nullable=True)


class LoyaltyAccounts(Base):
    __tablename__ = "loyalty_accounts"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    member_number = Column(String)
    tier = Column(String)
    miles_balance = Column(Integer)
    lifetime_miles = Column(Integer)
    tier_expiry_date = Column(String, nullable=True)
    enrolled_at = Column(String, nullable=True)
    updated_at = Column(String, nullable=True)


class LoyaltyRewards(Base):
    __tablename__ = "loyalty_rewards"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(String, nullable=True)
    reward_type = Column(String)
    miles_required = Column(Integer)
    min_tier = Column(String)
    is_active = Column(Integer)
    valid_from = Column(String, nullable=True)
    valid_until = Column(String, nullable=True)


class MilesTransactions(Base):
    __tablename__ = "miles_transactions"

    id = Column(Integer, primary_key=True)
    loyalty_account_id = Column(Integer)
    booking_id = Column(Integer, nullable=True)
    transaction_type = Column(String)
    miles_amount = Column(Integer)
    description = Column(String, nullable=True)
    created_at = Column(String, nullable=True)


class NotificationPreferences(Base):
    __tablename__ = "notification_preferences"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    email_flight_status = Column(Integer)
    email_booking_confirmation = Column(Integer)
    email_check_in_reminder = Column(Integer)
    email_promotions = Column(Integer)
    push_flight_status = Column(Integer)
    push_gate_changes = Column(Integer)
    push_boarding_call = Column(Integer)
    push_promotions = Column(Integer)
    sms_flight_status = Column(Integer)
    sms_check_in_reminder = Column(Integer)


class OperationalAlerts(Base):
    __tablename__ = "operational_alerts"

    id = Column(Integer, primary_key=True)
    created_by_admin_id = Column(Integer, nullable=True)
    flight_id = Column(Integer, nullable=True)
    alert_type = Column(String)
    severity = Column(String)
    title = Column(String)
    message = Column(String)
    is_published = Column(Integer)
    published_at = Column(String, nullable=True)
    expires_at = Column(String, nullable=True)
    created_at = Column(String, nullable=True)


class Payments(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)
    booking_id = Column(Integer)
    amount = Column(Float)
    currency = Column(String)
    payment_method = Column(String)
    payment_provider = Column(String, nullable=True)
    transaction_id = Column(String, nullable=True)
    status = Column(String)
    paid_at = Column(String, nullable=True)
    created_at = Column(String, nullable=True)


class PriceCalendar(Base):
    __tablename__ = "price_calendar"

    id = Column(Integer, primary_key=True)
    origin_code = Column(String)
    destination_code = Column(String)
    travel_date = Column(String)
    cabin_class = Column(String)
    lowest_price = Column(Float)
    seats_available = Column(Integer)
    updated_at = Column(String, nullable=True)


class Profiles(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    first_name = Column(String)
    last_name = Column(String)
    phone = Column(String, nullable=True)
    date_of_birth = Column(String, nullable=True)
    nationality = Column(String, nullable=True)
    passport_number = Column(String, nullable=True)
    passport_expiry = Column(String, nullable=True)
    miles_balance = Column(Integer)
    loyalty_tier = Column(String)


class Promotions(Base):
    __tablename__ = "promotions"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String, nullable=True)
    promo_code = Column(String, nullable=True)
    discount_type = Column(String)
    discount_value = Column(Float)
    min_booking_amount = Column(Float, nullable=True)
    applicable_cabin_class = Column(String, nullable=True)
    origin_code = Column(String, nullable=True)
    destination_code = Column(String, nullable=True)
    min_tier_required = Column(String, nullable=True)
    valid_from = Column(String)
    valid_until = Column(String)
    max_uses = Column(Integer, nullable=True)
    current_uses = Column(Integer)
    is_active = Column(Integer)
    created_at = Column(String, nullable=True)


class Routes(Base):
    __tablename__ = "routes"

    id = Column(Integer, primary_key=True)
    origin_code = Column(String)
    destination_code = Column(String)
    distance_km = Column(Integer, nullable=True)
    typical_duration_minutes = Column(Integer, nullable=True)
    is_active = Column(Integer)


class SavedPaymentMethods(Base):
    __tablename__ = "saved_payment_methods"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    payment_type = Column(String)
    card_last_four = Column(String, nullable=True)
    card_brand = Column(String, nullable=True)
    card_expiry_month = Column(Integer, nullable=True)
    card_expiry_year = Column(Integer, nullable=True)
    billing_name = Column(String, nullable=True)
    is_default = Column(Integer)
    token = Column(String, nullable=True)
    created_at = Column(String, nullable=True)


class SavedTravelers(Base):
    __tablename__ = "saved_travelers"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    first_name = Column(String)
    last_name = Column(String)
    date_of_birth = Column(String, nullable=True)
    nationality = Column(String, nullable=True)
    passport_number = Column(String, nullable=True)
    passport_expiry = Column(String, nullable=True)
    relationship = Column(String, nullable=True)
    created_at = Column(String, nullable=True)


class Seats(Base):
    __tablename__ = "seats"

    id = Column(Integer, primary_key=True)
    flight_id = Column(Integer)
    seat_number = Column(String)
    cabin_class = Column(String)
    is_available = Column(Integer)
    is_extra_legroom = Column(Integer)
    is_window = Column(Integer)
    is_aisle = Column(Integer)
    price_surcharge = Column(Float)


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String)
    password = Column(String)
    role = Column(String)
    created_at = Column(String, nullable=True)


