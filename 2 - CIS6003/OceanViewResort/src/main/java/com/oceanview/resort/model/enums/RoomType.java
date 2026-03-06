package com.oceanview.resort.model.enums;

/**
 * Enumeration representing the different room types available at Ocean View Resort.
 * Each room type has a display name, base nightly rate, and maximum occupancy.
 */
public enum RoomType {
    SINGLE("Single", 100.00, 1),
    DOUBLE("Double", 150.00, 2),
    DELUXE_OCEAN_VIEW("Deluxe Ocean View", 200.00, 3),
    DELUXE_OCEAN_SUITE("Deluxe Ocean Suite", 250.00, 2),
    FAMILY_SUITE("Family Suite", 300.00, 5);

    private final String displayName;
    private final double baseRate;
    private final int maxOccupancy;

    RoomType(String displayName, double baseRate, int maxOccupancy) {
        this.displayName = displayName;
        this.baseRate = baseRate;
        this.maxOccupancy = maxOccupancy;
    }

    public String getDisplayName() {
        return displayName;
    }

    public double getBaseRate() {
        return baseRate;
    }

    public int getMaxOccupancy() {
        return maxOccupancy;
    }
}
