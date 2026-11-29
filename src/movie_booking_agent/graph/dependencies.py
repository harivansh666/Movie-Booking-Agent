from movie_booking_agent.repositories.showtime_repository import ShowTimeRepository
from movie_booking_agent.data.seed import build_seed_data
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
    
    return AppDependencies(
        movies = MovieRepository(seed), 
        movies=MovieRepository(seed.movies),
        showtimes=ShowtimeRepository(seed.cinemas, seed.shows),
        seats=SeatRepository(seed.seats),
        bookings=BookingRepository(seed.bookings),
        # payments=PaymentService(failure_rate=payment_failure_rate),
        users={user.id: user for user in seed.users},
        )
