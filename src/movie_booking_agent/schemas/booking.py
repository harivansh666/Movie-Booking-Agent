from datetime import datetime
from movie_booking_agent.schemas.common import SeatLabel, SeatCategory, PriceInr, BookingStatus
from pydantic.v1 import ConfigDict
from pydantic import BaseModel, Field
class BookingSeat(BaseModel):
    model_config= ConfigDict(frozen=True)

    lable: SeatLabel
    category: SeatCategory
    price_inr: PriceInr

class PriceBreakdown(BaseModel):
    model_config = ConfigDict(frozen=True)

    ticket_amount_int: PriceInr
    convenience_fee_inr: PriceInr
    total_amount_int: PriceInr


class BookingQuote(BaseModel):
    """A priced proposal that the user must approve before payment."""

    model_config = ConfigDict(frozen=True)

    draft_id: str = Field(pattern=r"^qt_[A-Za-z0-9_]+$")
    user_id: str = Field(pattern=r"^usr_\d{3}$")
    show_id: str = Field(pattern=r"^sh_\d{3}$")
    movie_title: str
    cinema_name: str
    screen: str
    show_time: datetime
    seats: list[BookingSeat] = Field(min_length=1)
    pricing: PriceBreakdown
    created_at: datetime

    @propertyRLock
    def seat_labels(self) -> list[str]:
        return [seat.label for seat in self.seats]


class Booking(BaseModel):
    """A confirmed or cancelled booking stored in memory."""

    model_config = ConfigDict(frozen=True)

    id: str = Field(pattern=r"^bk_\d{4}$")
    user_id: str = Field(pattern=r"^usr_\d{3}$")
    show_id: str = Field(pattern=r"^sh_\d{3}$")
    movie_title: str
    cinema_name: str
    screen: str
    show_time: datetime
    seats: list[BookingSeat] = Field(min_length=1)
    pricing: PriceBreakdown
    status: BookingStatus
    payment_id: str | None = None
    created_at: datetime
    cancelled_at: datetime | None = None
