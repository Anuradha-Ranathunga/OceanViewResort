package com.oceanview.resort.dto;

import com.oceanview.resort.model.Reservation;
import java.util.List;

/**
 * Data Transfer Object for dashboard statistics and display data.
 */
public class DashboardDTO {

    private long totalReservations;
    private long checkInsToday;
    private long checkOutsToday;
    private long availableRooms;
    private long totalRooms;
    private List<Reservation> recentReservations;

    public DashboardDTO() {}

    // Getters and Setters
    public long getTotalReservations() { return totalReservations; }
    public void setTotalReservations(long totalReservations) { this.totalReservations = totalReservations; }

    public long getCheckInsToday() { return checkInsToday; }
    public void setCheckInsToday(long checkInsToday) { this.checkInsToday = checkInsToday; }

    public long getCheckOutsToday() { return checkOutsToday; }
    public void setCheckOutsToday(long checkOutsToday) { this.checkOutsToday = checkOutsToday; }

    public long getAvailableRooms() { return availableRooms; }
    public void setAvailableRooms(long availableRooms) { this.availableRooms = availableRooms; }

    public long getTotalRooms() { return totalRooms; }
    public void setTotalRooms(long totalRooms) { this.totalRooms = totalRooms; }

    public List<Reservation> getRecentReservations() { return recentReservations; }
    public void setRecentReservations(List<Reservation> recentReservations) { this.recentReservations = recentReservations; }
}
