from movie_booking_agent.schemas.user import User
from movie_booking_agent.repositories.booking_repository import BookingRepository
from movie_booking_agent.repositories import showtime_repository
from movie_booking_agent.repositories.seat_repository import SeatRepository
from movie_booking_agent.repositories.movie_repository import MovieRepository

class AppDependencies:
    movies: MovieRepository
    seats: SeatRepository
    showtimes: showtime_repository
    bookings: BookingRepository
    users: dict[str, User]
def build_dependencies(*, payment_falure: float = 0.0)-> AppDependencies:
    seed = build_seed_data()
    
    return AppDependencies(movies= MovieRepository(seed))