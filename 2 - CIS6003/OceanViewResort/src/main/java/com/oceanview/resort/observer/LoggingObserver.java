package com.oceanview.resort.observer;

import com.oceanview.resort.model.Reservation;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Component;

/**
 * Concrete Observer that logs reservation events.
 * Demonstrates the Observer pattern by reacting to reservation lifecycle events.
 */
@Component
public class LoggingObserver implements ReservationObserver {

    private static final Logger logger = LoggerFactory.getLogger(LoggingObserver.class);

    @Override
    public void onReservationCreated(Reservation reservation) {
        logger.info("NEW RESERVATION: {} created for guest '{}' - Room: {} | Check-in: {} | Check-out: {}",
                reservation.getReservationNumber(),
                reservation.getGuestName(),
                reservation.getRoomType().getDisplayName(),
                reservation.getCheckInDate(),
                reservation.getCheckOutDate());
    }

    @Override
    public void onReservationStatusChanged(Reservation reservation, String oldStatus, String newStatus) {
        logger.info("STATUS CHANGE: Reservation {} changed from '{}' to '{}' for guest '{}'",
                reservation.getReservationNumber(),
                oldStatus, newStatus,
                reservation.getGuestName());
    }

    @Override
    public void onReservationCancelled(Reservation reservation) {
        logger.warn("CANCELLATION: Reservation {} for guest '{}' has been cancelled",
                reservation.getReservationNumber(),
                reservation.getGuestName());
    }
}
