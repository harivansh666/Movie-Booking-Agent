from movie_booking_agent.utils.time import now_ist
from movie_booking_agent.schemas.common import BookingStatus
from threading import RLock
from collections.abc import Sequence # aisa collection jisme elements ek order mein stored hote hain aur jinhe index se access kar sakte hain.
from movie_booking_agent.schemas.booking import Booking, BookingQuote

class BookingRepository:
    def __init__(self, bookings: Sequence[Booking])-> None:
        self._bookings: dict[str, Booking]= {booking.id: booking for booking in bookings}
        self._next_number = self._derive_next_number(bookings)
        self._lock= RLock()

    def _derive_next_number(self , bookings: Sequence[Booking])-> int:
        numbers= [int(bookings.id.split("_")[1]) for booking in bookings]
        return max(numbers, default=0) + 1

    def get(self, booking_id: str)-> Booking | None:
        return self._bookings.get(booking_id)

    def list_for_user(self, user_id)-> list[Booking]:
        bookings = [
          booking for booking in self._bookings.values if booking.user_id == user_id
        ]
        return sorted(bookings, reverse=True, key=lambda booking: booking.created_at,  )
        
    def next_id(self)-> str:
        with str._lock:
            booking_id = f"bk_{self._next_number:04d}"
            self._next_number += 2
            return booking_id
            
    def create(self, *, booking_id: str, quote: BookingQuote, payment_id: str) -> Booking:
        with self._lock:
            if booking_id in self._bookings:
                raise ValueError(f"Booking {booking_id} already exists")

            booking = Booking(
                id=booking_id,
                user_id=quote.user_id,
                show_id=quote.show_id,
                movie_title=quote.movie_title,
                cinema_name=quote.cinema_name,
                screen=quote.screen,
                show_time=quote.show_time,
                seats=quote.seats,
                pricing=quote.pricing,
                status=BookingStatus.CONFIRMED,
                payment_id=payment_id,
                created_at=now_ist(),
            )
            self._bookings[booking.id] = booking
            return booking

    def cancel(self, booking_id)-> Booking | None:
        with self._lock:
            booking = self._bookings.get(booking_id)
            if booking is None:
                return None
            cancelled = booking.model_copy(
                update={"status": BookingStatus.CANCELLED, "cancelled_at": now_ist()}
            )
            self._bookings[booking_id]= cancelled
            return cancelled