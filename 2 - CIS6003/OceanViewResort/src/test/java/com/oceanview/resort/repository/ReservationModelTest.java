package com.oceanview.resort.repository;

import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.enums.ReservationStatus;
import com.oceanview.resort.model.enums.RoomType;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.time.LocalDate;

import static org.junit.jupiter.api.Assertions.*;

/**
 * Unit tests for the Reservation model entity.
 * Tests calculated properties and data integrity.
 */
class ReservationModelTest {

    @Test
    @DisplayName("TC35: Should calculate correct number of nights")
    void testGetNumberOfNights_ShouldCalculateCorrectly() {
        Reservation reservation = new Reservation();
        reservation.setCheckInDate(LocalDate.of(2024, 5, 10));
        reservation.setCheckOutDate(LocalDate.of(2024, 5, 14));

        assertEquals(4, reservation.getNumberOfNights());
    }

    @Test
    @DisplayName("TC36: Should return 0 nights when dates are null")
    void testGetNumberOfNights_NullDates_ShouldReturnZero() {
        Reservation reservation = new Reservation();

        assertEquals(0, reservation.getNumberOfNights());
    }

    @Test
    @DisplayName("TC37: Should calculate correct estimated total")
    void testGetEstimatedTotal_ShouldMultiplyRateByNights() {
        Reservation reservation = new Reservation();
        reservation.setRoomType(RoomType.DELUXE_OCEAN_SUITE);
        reservation.setCheckInDate(LocalDate.of(2024, 5, 10));
        reservation.setCheckOutDate(LocalDate.of(2024, 5, 15));

        // 5 nights * $250 = $1250
        assertEquals(1250.00, reservation.getEstimatedTotal(), 0.01);
    }

    @Test
    @DisplayName("TC38: Should return 0 estimated total when room type is null")
    void testGetEstimatedTotal_NullRoomType_ShouldReturnZero() {
        Reservation reservation = new Reservation();
        reservation.setCheckInDate(LocalDate.of(2024, 5, 10));
        reservation.setCheckOutDate(LocalDate.of(2024, 5, 14));

        assertEquals(0.0, reservation.getEstimatedTotal());
    }

    @Test
    @DisplayName("TC39: Should default status to CONFIRMED")
    void testDefaultStatus_ShouldBeConfirmed() {
        Reservation reservation = new Reservation();
        assertEquals(ReservationStatus.CONFIRMED, reservation.getStatus());
    }

    @Test
    @DisplayName("TC40: Room type base rates should be correct")
    void testRoomTypeRates_ShouldMatchExpectedValues() {
        assertEquals(100.00, RoomType.SINGLE.getBaseRate());
        assertEquals(150.00, RoomType.DOUBLE.getBaseRate());
        assertEquals(200.00, RoomType.DELUXE_OCEAN_VIEW.getBaseRate());
        assertEquals(250.00, RoomType.DELUXE_OCEAN_SUITE.getBaseRate());
        assertEquals(300.00, RoomType.FAMILY_SUITE.getBaseRate());
    }
}
