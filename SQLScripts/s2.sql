-- Enable UUID generation
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Enums (single quotes for literals)
CREATE TYPE ResourceStatus AS ENUM ('ACTIVE', 'INACTIVE');
CREATE TYPE ShowStatus AS ENUM ('SCHEDULED', 'CANCELLED', 'COMPLETED');
CREATE TYPE TicketStatus AS ENUM ('ACTIVE', 'CANCELLED', 'USED');
CREATE TYPE PaymentStatus AS ENUM ('PENDING', 'SUCCESS', 'FAILED', 'REFUNDED');
CREATE TYPE BookingStatus AS ENUM ('REQUESTED', 'LOCKED', 'CONFIRMED', 'CANCELLED', 'EXPIRED');
CREATE TYPE SeatState AS ENUM ('FREE', 'LOCKED', 'SOLD');

-- Users (renamed from User to avoid reserved keyword)
CREATE TABLE users (
    user_id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    username TEXT NOT NULL,
    password TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    phone VARCHAR(20) NOT NULL,
    status ResourceStatus DEFAULT 'ACTIVE',
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT valid_phone_format CHECK (phone ~ '^\+[1-9]\d{1,14}$')
);

CREATE INDEX idx_users_status ON users(status);

-- Movies
CREATE TABLE movies (
    movie_id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    title TEXT NOT NULL,
    description TEXT,
    duration INTEGER NOT NULL, -- minutes
    genre TEXT[] NOT NULL,
    language VARCHAR(20) NOT NULL,
    release_date DATE NOT NULL,
    status ResourceStatus DEFAULT 'ACTIVE',
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT valid_movie_duration CHECK (duration > 80)
);

CREATE INDEX idx_movies_title ON movies(title);
CREATE INDEX idx_movies_status ON movies(status);
CREATE INDEX idx_movies_genre ON movies USING GIN(genre);

-- Theaters
CREATE TABLE theaters (
    theater_id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    name TEXT NOT NULL,
    address TEXT NOT NULL,
    city VARCHAR(100) NOT NULL,
    status ResourceStatus DEFAULT 'ACTIVE',
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_theaters_city ON theaters(city);
CREATE INDEX idx_theaters_status ON theaters(status);

-- Screens (RESTRICT to preserve history on soft-delete)
CREATE TABLE screens (
    screen_id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    name TEXT NOT NULL,
    capacity INTEGER NOT NULL,
    theater_id UUID NOT NULL REFERENCES theaters(theater_id) ON DELETE RESTRICT,
    status ResourceStatus DEFAULT 'ACTIVE',
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT valid_screen_capacity CHECK (capacity >0)

);

CREATE INDEX idx_screens_theater_id ON screens(theater_id);
CREATE INDEX idx_screens_status ON screens(status);

-- Seats
CREATE TABLE seats (
    seat_id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    row VARCHAR(5) NOT NULL,
    seat_number INTEGER NOT NULL,
    category TEXT NOT NULL,
    screen_id UUID NOT NULL REFERENCES screens(screen_id) ON DELETE RESTRICT,
    status ResourceStatus DEFAULT 'ACTIVE',
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_seats_screen_id ON seats(screen_id);
CREATE INDEX idx_seats_status ON seats(status);
CREATE UNIQUE INDEX idx_seats_row_number ON seats(screen_id, row, seat_number);

-- Showtimes
CREATE TABLE showtimes (
    showtime_id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    movie_id UUID NOT NULL REFERENCES movies(movie_id) ON DELETE RESTRICT,
    screen_id UUID NOT NULL REFERENCES screens(screen_id) ON DELETE RESTRICT,
    show_date DATE NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    status ShowStatus NOT NULL DEFAULT 'SCHEDULED',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT valid_time_range CHECK (end_time > start_time)
);

CREATE INDEX idx_showtimes_movie_id ON showtimes(movie_id);
CREATE INDEX idx_showtimes_screen_id ON showtimes(screen_id);
CREATE INDEX idx_showtimes_show_date ON showtimes(show_date);
CREATE INDEX idx_showtimes_status ON showtimes(status);

-- ShowSeats (version for optimistic concurrency)
CREATE TABLE show_seats (
    show_seat_id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    showtime_id UUID NOT NULL REFERENCES showtimes(showtime_id) ON DELETE RESTRICT,
    seat_id UUID NOT NULL REFERENCES seats(seat_id) ON DELETE RESTRICT,
    state SeatState NOT NULL DEFAULT 'FREE',
    price DECIMAL(10,2) NOT NULL,
    version INTEGER NOT NULL DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT valid_seat_price CHECK (price >0)
);

CREATE INDEX idx_show_seats_showtime_id ON show_seats(showtime_id);
CREATE INDEX idx_show_seats_seat_id ON show_seats(seat_id);
CREATE INDEX idx_show_seats_state ON show_seats(state);
CREATE UNIQUE INDEX idx_show_seats_showtime_seat ON show_seats(showtime_id, seat_id);

-- Bookings
CREATE TABLE bookings (
    booking_id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES users(user_id) ON DELETE RESTRICT,
    showtime_id UUID NOT NULL REFERENCES showtimes(showtime_id) ON DELETE RESTRICT,
    status BookingStatus NOT NULL DEFAULT 'REQUESTED',
    hold_expire_at TIMESTAMPTZ,
    total_amount DECIMAL(10,2) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT valid_bookig_total_amount CHECK (total_amount > 0)
);

CREATE INDEX idx_bookings_user_id ON bookings(user_id);
CREATE INDEX idx_bookings_showtime_id ON bookings(showtime_id);
CREATE INDEX idx_bookings_status ON bookings(status);
CREATE INDEX idx_bookings_hold_expire_at ON bookings(hold_expire_at);

-- Payments
CREATE TABLE payments (
    payment_id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    booking_id UUID NOT NULL REFERENCES bookings(booking_id) ON DELETE RESTRICT,
    amount DECIMAL(10,2) NOT NULL,
    payment_method VARCHAR(50) NOT NULL,
    status PaymentStatus NOT NULL DEFAULT 'PENDING',
    transaction_id VARCHAR(255),
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT valid_payment_amount CHECK (amount > 0)
);

CREATE INDEX idx_payments_booking_id ON payments(booking_id);
CREATE INDEX idx_payments_transaction_id ON payments(transaction_id);
CREATE INDEX idx_payments_status ON payments(status);

-- Tickets
CREATE TABLE tickets (
    ticket_id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    ticket_number VARCHAR(32) NOT NULL UNIQUE,
    booking_id UUID NOT NULL REFERENCES bookings(booking_id) ON DELETE RESTRICT,
    show_seat_id UUID NOT NULL REFERENCES show_seats(show_seat_id) ON DELETE RESTRICT,
    status TicketStatus NOT NULL DEFAULT 'ACTIVE',
    issued_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_tickets_booking_id ON tickets(booking_id);
CREATE INDEX idx_tickets_show_seat_id ON tickets(show_seat_id);
CREATE INDEX idx_tickets_status ON tickets(status);