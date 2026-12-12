from datetime import date, datetime, timezone
from typing import Literal
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator, model_validator


def new_id(prefix: str) -> str:
    """Short readable IDs like TRIP-3F9A1C2B."""
    return f"{prefix}-{uuid4().hex[:8].upper()}"


# ---------- 1. Intake agent output ----------
class TripRequest(BaseModel):
    customer_name: str
    customer_email: str | None
    origin_city: str = Field(description="City the customer flies from")
    destinations: list[str] = Field(description="Places in Sri Lanka, e.g. Kandy, Ella")
    start_date: date
    end_date: date
    adults: int
    children: int
    budget_usd: float = Field(description="Total budget for the whole trip in USD")
    hotel_style: Literal["budget", "mid-range", "luxury"]
    interests: list[str] = Field(description="e.g. beaches, wildlife, culture")
    dietary_needs: str | None
    notes: str | None

    @field_validator("adults")
    @classmethod
    def at_least_one_adult(cls, v):
        if v < 1:
            raise ValueError("At least one adult must travel")
        return v

    @model_validator(mode="after")
    def check_dates(self):
        if self.start_date < date.today():
            raise ValueError("Start date is in the past")
        if self.end_date <= self.start_date:
            raise ValueError("End date must be after start date")
        return self


# ---------- 2. Research agent output ----------
class FlightPlan(BaseModel):
    airline: str
    depart_date: date
    return_date: date
    est_price_usd: float


class HotelPlan(BaseModel):
    name: str
    city: str
    nights: int
    est_price_per_night_usd: float


class RestaurantPlan(BaseModel):
    name: str
    city: str
    cuisine: str
    meal_date: date


class TripOption(BaseModel):
    option_id: Literal["A", "B", "C"]
    title: str = Field(description="Short name, e.g. 'Hill Country & Tea Trails'")
    summary: str
    flight: FlightPlan
    hotels: list[HotelPlan]
    restaurants: list[RestaurantPlan]
    est_total_usd: float
    sources: list[str] = Field(description="Web URLs or knowledge-base documents used")


class TripOptions(BaseModel):
    options: list[TripOption]

    @field_validator("options")
    @classmethod
    def exactly_three(cls, v):
        if len(v) != 3:
            raise ValueError("Research must return exactly 3 options")
        return v


# ---------- 3. Selection agent output ----------
class SelectedPlan(BaseModel):
    trip_id: str
    option: TripOption
    approved: bool = Field(description="True only after the customer approves plan + price")


# ---------- 4. Written by OUR CODE, never by the LLM ----------
class Booking(BaseModel):
    booking_id: str = Field(default_factory=lambda: new_id("BKG"))
    trip_id: str
    type: Literal["flight", "hotel", "restaurant"]
    provider: str              # "duffel", "mock-hotels", "mock-restaurants"
    reference: str             # confirmation code returned by the provider
    name: str                  # airline / hotel / restaurant name
    start: date
    end: date | None
    price_usd: float
    status: Literal["pending", "confirmed", "cancelled", "failed"]
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))