from langsmith.evaluation.evaluator import Category
from movie_booking_agent.schemas.common import SeatLabel, SeatCategory, PriceInr, SeatStatus
from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from enum import Enum
class ShowFormat(str ,Enum):
    TWO_D = "2D"
    THREE_D = "3D"
    IMAX = "IMAX"

class Cinema(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str = Field(pattern=r"^cn_\d{3}$")
    name: str = Field(min_length=1)
    city: str = Field(min_length=1)
    address: str = Field(min_length=1)
    amenities: list[str] = Field(default_factory=list)



class Show(BaseModel):
    """A scheduled screening of a movie at a cinema."""

    model_config = ConfigDict(frozen=True)

    id: str = Field(pattern=r"^sh_\d{3}$")
    movie_id: str = Field(pattern=r"^mv_\d{3}$")
    cinema_id: str = Field(pattern=r"^cn_\d{3}$")
    screen: str = Field(min_length=1)
    start_time: datetime
    language: str = Field(min_length=1)
    screen_format: ShowFormat

class ShowSeat(BaseModel):
    model_config= ConfigDict(frozen=True)
    
    show_id: str = Field(pattern=r"^sh_\d{3}$")
    lable: SeatLabel
    row: str= Field(min_length=1, max_length=1)
    number: int = Field(gt=1, le=99)
    category: SeatCategory
    price_inr: PriceInr
    status: SeatStatus = SeatStatus.AVAILABLE
    booking_id: str | None = None


class ShowOptions(BaseModel):
    """Flattened show data returned by showtime tools."""
    
    model_config = ConfigDict(frozen=True)
    show_id: str
    movie_id: str
    movie_title: str
    cinema_id: str
    cinema_name: str
    city: str
    screen: str
    start_time: datetime
    language: str
    screen_format: ShowFormat
    available_seats: int = Field(ge=0)
    min_price_inr: PriceInr

class SeatRowView(BaseModel):

    model_congig = ConfigDict(frozen=True)
    row: str
    category: Category
    price_inr: PriceInr
    availabe: list[str]
    booked: list[str]
    reserved: list[str]

class SeatMapView(BaseModel):
    model_config = ConfigDict(frozen=True)

    show_id: str
    movie_title: str
    cinema_name: str
    screen: str
    start_time: datetime
    available_seats: int = Field(ge=0)
    total_seats: int = Field(ge=0)
    rows: list[SeatRowView]