package com.oceanview.resort.observer;

import com.oceanview.resort.model.Reservation;
import org.springframework.stereotype.Component;
import java.util.ArrayList;
import java.util.List;

/**
 * Observer Design Pattern - Subject (Notifier).
 * Manages a list of observers and notifies them of reservation events.
 * Implements the Singleton pattern via Spring's default bean scope.
 */
@Component
public class ReservationNotifier {

    private final List<ReservationObserver> observers = new ArrayList<>();

    public void addObserver(ReservationObserver observer) {
        observers.add(observer);
    }

    public void removeObserver(ReservationObserver observer) {
        observers.remove(observer);
    }

    public void notifyReservationCreated(Reservation reservation) {
        for (ReservationObserver observer : observers) {
            observer.onReservationCreated(reservation);
        }
    }

    public void notifyStatusChanged(Reservation reservation, String oldStatus, String newStatus) {
        for (ReservationObserver observer : observers) {
            observer.onReservationStatusChanged(reservation, oldStatus, newStatus);
        }
    }

    public void notifyReservationCancelled(Reservation reservation) {
        for (ReservationObserver observer : observers) {
            observer.onReservationCancelled(reservation);
        }
    }

    public int getObserverCount() {
        return observers.size();
    }
}
