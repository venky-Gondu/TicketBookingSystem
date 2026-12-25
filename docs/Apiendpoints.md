# Ticket Booking System — API Design

### Base URL

`http://localhost:8000/v1`

### Auth

| Method | Endpoint | Intention |
|--------|----------|-----------|
| POST | `/v1/auth/register` | Register a new customer |
| POST | `/v1/auth/login` | Authenticate a user and generate access/refresh tokens |
| POST | `/v1/auth/logout` | Log out and invalidate the refresh token/session |
| POST | `/v1/auth/refresh` | Generate a new access token using a valid refresh token |
| GET | `/v1/users/me` | Get the authenticated user's profile |
| PATCH | `/v1/users/me` | Update the authenticated user's profile |

### Admin

| Method | Endpoint | Intention |
|--------|----------|-----------|
| GET | `/v1/users` | List users (admin only) |
| DELETE | `/v1/users/{user_id}` | Deactivate a user (sets is_active = false) |

### Movie Management

| Method | Endpoint | Intention |
|--------|----------|-----------|
| GET | `/v1/movies` | List available movies |
| GET | `/v1/movies/{movie_id}` | Get movie details |
| POST | `/v1/movies` | Add a movie (admin) |
| PUT | `/v1/movies/{movie_id}` | Replace movie details (admin) |
| PATCH | `/v1/movies/{movie_id}` | Partially update movie details (admin) |
| DELETE | `/v1/movies/{movie_id}` | Deactivate a movie (sets is_active = false) |

### Theater Management

| Method | Endpoint | Intention |
|--------|----------|-----------|
| GET | `/v1/theaters` | List theaters |
| GET | `/v1/theaters/{theater_id}` | Get theater details |
| POST | `/v1/theaters` | Register a theater (admin) |
| PUT | `/v1/theaters/{theater_id}` | Update theater details (admin) |
| DELETE | `/v1/theaters/{theater_id}` | Deactivate a theater (sets is_active = false) |
| GET | `/v1/theaters/{theater_id}/screens` | List screens belonging to a theater |

### Screen Management

| Method | Endpoint | Intention |
|--------|----------|-----------|
| POST | `/v1/theaters/{theater_id}/screens` | Add a screen to a theater (admin) |
| GET | `/v1/screens/{screen_id}` | Get screen details |
| PUT | `/v1/screens/{screen_id}` | Replace screen details (admin) |
| PATCH | `/v1/screens/{screen_id}` | Partially update screen details (admin) |
| DELETE | `/v1/screens/{screen_id}` | Deactivate a screen (sets is_active = false) |
| GET | `/v1/screens/{screen_id}/seats` | Retrieve the physical seat layout |

### Showtime Management

| Method | Endpoint | Intention |
|--------|----------|-----------|
| GET | `/v1/showtimes` | Search showtimes using movie, date and theater filters |
| GET | `/v1/showtimes/{showtime_id}` | Get details of a particular showtime |
| POST | `/v1/showtimes` | Schedule a movie on a particular screen (admin) |
| PATCH | `/v1/showtimes/{showtime_id}` | Update showtime details, or set status to CANCELLED (admin) |
| DELETE | `/v1/showtimes/{showtime_id}` | Deactivate a showtime (sets is_active = false) |
| GET | `/v1/showtimes/{showtime_id}/seats` | Retrieve seats and their availability for that showtime |

### Booking Management

| Method | Endpoint | Intention |
|--------|----------|-----------|
| POST | `/v1/bookings` | Create a booking and temporarily lock selected seats. user_id is derived from the access token. Payment is NOT initiated here. |
| GET | `/v1/bookings/{booking_id}` | Retrieve booking details |
| GET | `/v1/bookings` | Retrieve booking history of authenticated customer |
| POST | `/v1/bookings/{booking_id}/cancel` | Cancel a booking according to cancellation policy |

### Payment Management

| Method | Endpoint | Intention |
|--------|----------|-----------|
| POST | `/v1/bookings/{booking_id}/payments` | Initiate a payment attempt for a LOCKED booking (separate from booking creation) |
| GET | `/v1/bookings/{booking_id}/payments` | Retrieve payment attempts for a booking |
| GET | `/v1/payments/{payment_id}` | Retrieve payment status |
| POST | `/v1/payments/webhook` | Receive payment-provider notifications |

### Ticket Management

| Method | Endpoint | Intention |
|--------|----------|-----------|
| GET | `/v1/bookings/{booking_id}/tickets` | Retrieve tickets associated with a booking |
| GET | `/v1/tickets/{ticket_id}` | Retrieve individual ticket details |
| GET | `/v1/tickets/{ticket_id}/download` | Download or retrieve the ticket |

### Design Decisions

1. **user_id derived from access token** — The client does not send `user_id` in the request body. It is extracted from the JWT access token in the `Authorization` header.

2. **Booking creation separated from payment initiation** — `POST /v1/bookings` only locks seats and creates a `LOCKED` booking. Payment is initiated separately via `POST /v1/bookings/{booking_id}/payments`.

3. **Deactivation instead of physical deletion** — All `DELETE` endpoints perform logical deactivation by setting `is_active = false` on the resource, rather than physically removing it from the store.

4. **Standardized response envelopes** — All responses use either `{ "success": true, "data": ... }` or `{ "success": false, "error": { "code": ..., "message": ... } }`.

5. **Showtime cancellation via PATCH** — Use `PATCH /v1/showtimes/{showtime_id}` with `{ "status": "CANCELLED" }` to cancel a showtime. `DELETE` only deactivates (sets `is_active = false`).
