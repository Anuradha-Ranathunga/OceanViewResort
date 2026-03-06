package com.oceanview.resort.observer;

import com.oceanview.resort.model.Reservation;

/**
 * Observer Design Pattern - Observer interface.
 * Defines the contract for objects that want to be notified of reservation events.
 */
public interface ReservationObserver {

    /**
     * Called when a new reservation is created.
     */
    void onReservationCreated(Reservation reservation);

    /**
     * Called when a reservation status changes.
     */
    void onReservationStatusChanged(Reservation reservation, String oldStatus, String newStatus);

    /**
     * Called when a reservation is cancelled.
     */
    void onReservationCancelled(Reservation reservation);
}
