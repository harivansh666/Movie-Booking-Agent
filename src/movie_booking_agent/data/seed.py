"""Realistic in-memory seed data for movies, cinemas, shows, seats and bookings.

Seed data is intentionally generated around "today" so the console app always
has upcoming shows. No business rules live here beyond demo data shape.
"""

from __future__ import annotations

from movie_booking_agent.utils.pricing import CONVENIENCE_FEE_PER_TICKET_INR
from movie_booking_agent.utils.time import now_ist, IST
from movie_booking_agent.schemas.booking import Booking, BookingSeat, PriceBreakdown
from movie_booking_agent.schemas.common import SeatCategory, SeatStatus, BookingStatus
from movie_booking_agent.schemas.showtime import Cinema, ShowSeat, ShowFormat, Show
from movie_booking_agent.schemas.movie import Movie, Certification
from movie_booking_agent.schemas.user import User
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta


SEED_USERS: list[User] = [
    User(
        id="usr_001",
        name="Aarav Sharma",
        email="aarav.sharma@example.com",
        phone="+919876543210",
    ),
    User(
        id="usr_002",
        name="Priya Verma",
        email="priya.verma@example.com",
        phone="+919876543211",
    ),
    User(
        id="usr_003",
        name="Rohan Singh",
        email="rohan.singh@example.com",
        phone="+919876543212",
    ),
]

SEED_MOVIES: list[Movie] = [
    Movie(
        id="mv_001",
        title="Interstellar",
        description=(
            "A former NASA pilot travels through a wormhole in search of a new "
            "home for humanity as Earth becomes uninhabitable."
        ),
        genres=["Sci-Fi", "Drama", "Adventure"],
        languages=["English"],
        duration_minutes=169,
        rating=8.7,
        certification=Certification.UA,
        release_date=date(2014, 11, 7),
    ),
    Movie(
        id="mv_002",
        title="Inception",
        description=(
            "A skilled thief who steals secrets from dreams is offered a chance "
            "at redemption if he can plant an idea in a target's mind."
        ),
        genres=["Sci-Fi", "Thriller", "Action"],
        languages=["English"],
        duration_minutes=148,
        rating=8.8,
        certification=Certification.UA,
        release_date=date(2010, 7, 16),
    ),
    Movie(
        id="mv_003",
        title="The Dark Knight",
        description=(
            "Batman faces the Joker, a criminal mastermind determined to plunge "
            "Gotham into chaos and test the city's moral limits."
        ),
        genres=["Action", "Crime", "Drama"],
        languages=["English", "Hindi"],
        duration_minutes=152,
        rating=9.0,
        certification=Certification.UA,
        release_date=date(2008, 7, 18),
    ),
    Movie(
        id="mv_004",
        title="Avatar",
        description=(
            "A paraplegic marine is sent to the moon Pandora, where he becomes "
            "caught between obeying orders and protecting the Na'vi people."
        ),
        genres=["Sci-Fi", "Action", "Adventure"],
        languages=["English", "Hindi", "Telugu"],
        duration_minutes=162,
        rating=8.2,
        certification=Certification.UA,
        release_date=date(2009, 12, 18),
    ),
]

SEED_CINEMAS: list[Cinema] = [
    Cinema(
        id="cn_001",
        name="PVR Elante",
        city="Chandigarh",
        address="Level 3, Elante Mall, Industrial Area Phase 1",
        amenities=["IMAX", "Dolby Atmos", "Recliners", "Parking"],
    ),
    Cinema(
        id="cn_002",
        name="INOX Sector 17",
        city="Chandigarh",
        address="SCO 45, Sector 17",
        amenities=["4K Projection", "Dolby Atmos", "Food Court"],
    ),
    Cinema(
        id="cn_003",
        name="Cinepolis Bestech Square",
        city="Mohali",
        address="Bestech Square Mall, Sector 66",
        amenities=["4K Projection", "Recliners", "Parking"],
    ),
    Cinema(
        id="cn_004",
        name="PVR VR Punjab",
        city="Mohali",
        address="VR Punjab Mall, Sector 118",
        amenities=["Dolby Atmos", "Food Court"],
    ),
    Cinema(
        id="cn_005",
        name="INOX Amritsar",
        city="Amritsar",
        address="Alpha One Mall, MBM Farms",
        amenities=["4K Projection", "Recliners"],
    ),
    Cinema(
        id="cn_006",
        name="PVR Trillium",
        city="Amritsar",
        address="Trillium Mall, Ranjit Avenue",
        amenities=["Dolby Atmos", "Parking"],
    ),
]

SHOW_SLOTS: tuple[time, ...] = (time(10, 30), time(15, 0), time(19, 30))
SEAT_ROWS = "ABCDEFGHIJ"
SEATS_PER_ROW = 12

_CATEGORY_PRICES: dict[SeatCategory, int] = {
    SeatCategory.REGULAR: 250,
    SeatCategory.PREMIUM: 350,
    SeatCategory.RECLINER: 500,
}


@dataclass(frozen=True)
class SeedData:
    movies: list[Movie]
    cinemas: list[Cinema]
    shows: list[Show]
    seats: dict[str, dict[str, ShowSeat]]
    bookings: list[Booking]
    users: list[User]


def _seat_category(row_index: int) -> SeatCategory:
    if row_index <= 2:
        return SeatCategory.REGULAR
    if row_index <= 6:
        return SeatCategory.PREMIUM
    return SeatCategory.RECLINER


def _format_for(cinema: Cinema, slot_index: int) -> ShowFormat:
    if cinema.id == "cn_001" and slot_index == 2:
        return ShowFormat.IMAX
    if slot_index == 1:
        return ShowFormat.THREE_D
    return ShowFormat.TWO_D


def _price_for(category: SeatCategory, screen_format: ShowFormat) -> int:
    surcharge = {ShowFormat.TWO_D: 0, ShowFormat.THREE_D: 50, ShowFormat.IMAX: 100}
    return _CATEGORY_PRICES[category] + surcharge[screen_format]


def _build_shows(today: date) -> list[Show]:
    cinemas_by_city: dict[str, list[Cinema]] = {}
    for cinema in SEED_CINEMAS:
        cinemas_by_city.setdefault(cinema.city, []).append(cinema)

    shows: list[Show] = []
    for day_offset in range(3):
        show_date = today + timedelta(days=day_offset)
        for movie_index, movie in enumerate(SEED_MOVIES):
            for city_index, city in enumerate(cinemas_by_city):
                city_cinemas = cinemas_by_city[city]
                for slot_index, slot in enumerate(SHOW_SLOTS):
                    cinema_index = (
                        movie_index + slot_index + city_index
                    ) % len(city_cinemas)
                    cinema = city_cinemas[cinema_index]
                    show_id = f"sh_{len(shows) + 1:03d}"
                    shows.append(
                        Show(
                            id=show_id,
                            movie_id=movie.id,
                            cinema_id=cinema.id,
                            screen=f"Screen {(movie_index + slot_index) % 3 + 1}",
                            start_time=datetime.combine(show_date, slot, tzinfo=IST),
                            language=movie.languages[slot_index % len(movie.languages)],
                            screen_format=_format_for(cinema, slot_index),
                        )
                    )
    return shows


def _build_seats(shows: list[Show]) -> dict[str, dict[str, ShowSeat]]:
    seats_by_show: dict[str, dict[str, ShowSeat]] = {}

    for show in shows:
        show_number = int(show.id.split("_")[1])
        show_seats: dict[str, ShowSeat] = {}

        for row_index, row in enumerate(SEAT_ROWS):
            category = _seat_category(row_index)
            price = _price_for(category, show.screen_format)
            for number in range(1, SEATS_PER_ROW + 1):
                label = f"{row}{number}"
                status = SeatStatus.AVAILABLE
                noise = show_number * 13 + row_index * 7 + number
                if row_index >= 2 and noise % 23 == 0:
                    status = SeatStatus.BOOKED
                elif row_index >= 2 and noise % 37 == 0:
                    status = SeatStatus.RESERVED

                show_seats[label] = ShowSeat(
                    show_id=show.id,
                    label=label,
                    row=row,
                    number=number,
                    category=category,
                    price_inr=price,
                    status=status,
                )
        seats_by_show[show.id] = show_seats

    return seats_by_show


def _find_show(
    shows: list[Show],
    *,
    movie_id: str,
    city: str,
    day_offset: int,
    today: date,
) -> Show:
    cinemas_by_id = {cinema.id: cinema for cinema in SEED_CINEMAS}
    target_date = today + timedelta(days=day_offset)
    for show in shows:
        cinema = cinemas_by_id[show.cinema_id]
        if (
            show.movie_id == movie_id
            and cinema.city == city
            and show.start_time.date() == target_date
        ):
            return show
    raise RuntimeError(f"No seed show for {movie_id} in {city} on {target_date}")


def _mark_seats(
    seats: dict[str, dict[str, ShowSeat]],
    show_id: str,
    labels: list[str],
    booking_id: str,
) -> list[ShowSeat]:
    booked: list[ShowSeat] = []
    for label in labels:
        seat = seats[show_id][label]
        updated = seat.model_copy(
            update={"status": SeatStatus.BOOKED, "booking_id": booking_id}
        )
        seats[show_id][label] = updated
        booked.append(updated)
    return booked


def _free_seats(
    seats: dict[str, dict[str, ShowSeat]], show_id: str, labels: list[str]
) -> None:
    for label in labels:
        seat = seats[show_id][label]
        seats[show_id][label] = seat.model_copy(
            update={"status": SeatStatus.AVAILABLE, "booking_id": None}
        )


def _build_booking(
    *,
    booking_id: str,
    user_id: str,
    show: Show,
    seats: list[ShowSeat],
    created_at: datetime,
    status: BookingStatus,
    payment_id: str | None,
    cancelled_at: datetime | None = None,
) -> Booking:
    booking_seats = [
        BookingSeat(label=seat.label, category=seat.category, price_inr=seat.price_inr)
        for seat in seats
    ]
    ticket_amount = sum(seat.price_inr for seat in booking_seats)
    convenience_fee = CONVENIENCE_FEE_PER_TICKET_INR * len(booking_seats)
    movie = next(movie for movie in SEED_MOVIES if movie.id == show.movie_id)
    cinema = next(cinema for cinema in SEED_CINEMAS if cinema.id == show.cinema_id)

    return Booking(
        id=booking_id,
        user_id=user_id,
        show_id=show.id,
        movie_title=movie.title,
        cinema_name=cinema.name,
        screen=show.screen,
        show_time=show.start_time,
        seats=booking_seats,
        pricing=PriceBreakdown(
            ticket_amount_inr=ticket_amount,
            convenience_fee_inr=convenience_fee,
            total_amount_inr=ticket_amount + convenience_fee,
        ),
        status=status,
        payment_id=payment_id,
        created_at=created_at,
        cancelled_at=cancelled_at,
    )


def _build_seed_bookings(
    shows: list[Show],
    seats: dict[str, dict[str, ShowSeat]],
    today: date,
    now: datetime,
) -> list[Booking]:
    bookings: list[Booking] = []

    interstellar_show = _find_show(
        shows, movie_id="mv_001", city="Chandigarh", day_offset=1, today=today
    )
    interstellar_seats = _mark_seats(
        seats, interstellar_show.id, ["A1", "A2"], "bk_0001"
    )
    bookings.append(
        _build_booking(
            booking_id="bk_0001",
            user_id="usr_001",
            show=interstellar_show,
            seats=interstellar_seats,
            created_at=now - timedelta(days=2),
            status=BookingStatus.CONFIRMED,
            payment_id="pay_seed_0001",
        )
    )

    dark_knight_show = _find_show(
        shows, movie_id="mv_003", city="Mohali", day_offset=2, today=today
    )
    dark_knight_seats = _mark_seats(
        seats, dark_knight_show.id, ["E5", "E6"], "bk_0002"
    )
    bookings.append(
        _build_booking(
            booking_id="bk_0002",
            user_id="usr_001",
            show=dark_knight_show,
            seats=dark_knight_seats,
            created_at=now - timedelta(days=1),
            status=BookingStatus.CONFIRMED,
            payment_id="pay_seed_0002",
        )
    )

    inception_show = _find_show(
        shows, movie_id="mv_002", city="Chandigarh", day_offset=1, today=today
    )
    inception_seats = [seats[inception_show.id]["D3"]]
    _free_seats(seats, inception_show.id, ["D3"])
    bookings.append(
        _build_booking(
            booking_id="bk_0003",
            user_id="usr_001",
            show=inception_show,
            seats=inception_seats,
            created_at=now - timedelta(days=6),
            status=BookingStatus.CANCELLED,
            payment_id="pay_seed_0003",
            cancelled_at=now - timedelta(days=5),
        )
    )

    avatar_show = _find_show(
        shows, movie_id="mv_004", city="Amritsar", day_offset=1, today=today
    )
    avatar_seats = _mark_seats(seats, avatar_show.id, ["B1"], "bk_0004")
    bookings.append(
        _build_booking(
            booking_id="bk_0004",
            user_id="usr_002",
            show=avatar_show,
            seats=avatar_seats,
            created_at=now - timedelta(hours=8),
            status=BookingStatus.CONFIRMED,
            payment_id="pay_seed_0004",
        )
    )

    return bookings


def build_seed_data() -> SeedData:
    now = now_ist()
    today = now.date()
    shows = _build_shows(today)
    seats = _build_seats(shows)
    bookings = _build_seed_bookings(shows, seats, today, now)
    return SeedData(
        movies=SEED_MOVIES,
        cinemas=SEED_CINEMAS,
        shows=shows,
        seats=seats,
        bookings=bookings,
        users=SEED_USERS,
    )

# =============================================================================
# HINGLISH NOTES - src/movie_booking/data/seed_data.py KAISE KAAM KARTA HAI
# =============================================================================
#
# BIG PICTURE
# -----------
# Poora in-memory seed yahin generate hota hai.
# Movies, cinemas, shows, seats, users aur initial bookings yahin bante hain.
#
# WHERE IT FITS IN OUR PROJECT
# ----------------------------
# dependencies.py is seed ko repositories mein baantta hai.
# Tests fresh seed se start hote hain, isliye predictable hote hain.
#
# STEP-BY-STEP FLOW
# -----------------
# 1) 4 movies define hote hain.
# 2) 3 cities mein 6 cinemas bante hain.
# 3) 3 din ke 108 shows aur 12960 seats generate hote hain.
# 4) Kuch booked/reserved aur 4 bookings seed kiye jaate hain.
#
# STATE / DATA
# ------------
# SeedData dataclass: movies, cinemas, shows, seats, users, bookings.
#
# EXAMPLE TRACE
# -------------
# Fresh process -> sh_037 par C1/C2 available -> test unhi seats par chalte hain.
#   -> deterministic IDs tests ko stable banate hain.
#
# SAFETY / ERRORS
# ---------------
# Koi database nahi. Process restart par data wapas seed se banta hai.
# Shows relative to today hote hain, isliye kabhi stale nahi.
#
# NEXT STOP
# ---------
# Next file: repositories/movie_repository.py.
# Yahin se chain aage badhti hai.
#
# =============================================================================
