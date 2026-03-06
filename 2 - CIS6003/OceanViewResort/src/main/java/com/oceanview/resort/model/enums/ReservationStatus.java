package com.oceanview.resort.model.enums;

/**
 * Enumeration representing the lifecycle states of a reservation.
 */
public enum ReservationStatus {
    CONFIRMED("Confirmed"),
    CHECKED_IN("Checked-in"),
    CHECKED_OUT("Checked-out"),
    CANCELLED("Cancelled");

    private final String displayName;

    ReservationStatus(String displayName) {
        this.displayName = displayName;
    }

    public String getDisplayName() {
        return displayName;
    }
}
