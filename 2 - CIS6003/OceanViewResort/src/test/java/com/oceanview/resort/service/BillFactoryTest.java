package com.oceanview.resort.service;

import com.oceanview.resort.factory.BillFactory;
import com.oceanview.resort.model.Bill;
import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.enums.PaymentStatus;
import com.oceanview.resort.model.enums.RoomType;
import com.oceanview.resort.repository.BillRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.time.LocalDate;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.when;

/**
 * Unit tests for the BillFactory (Factory Design Pattern).
 * Tests the bill creation and charge calculation logic.
 */
@ExtendWith(MockitoExtension.class)
class BillFactoryTest {

    @Mock
    private BillRepository billRepository;

    private BillFactory billFactory;

    @BeforeEach
    void setUp() {
        when(billRepository.count()).thenReturn(0L);
        billFactory = new BillFactory(billRepository);
        billFactory.init();
    }

    private Reservation createReservation(RoomType roomType, int nights) {
        Reservation reservation = new Reservation();
        reservation.setGuestName("Test Guest");
        reservation.setRoomType(roomType);
        reservation.setCheckInDate(LocalDate.now());
        reservation.setCheckOutDate(LocalDate.now().plusDays(nights));
        return reservation;
    }

    @Test
    @DisplayName("TC29: Should create bill with correct room charges for Single room")
    void testCreateBill_SingleRoom_3Nights() {
        Reservation reservation = createReservation(RoomType.SINGLE, 3);
        Bill bill = billFactory.createBill(reservation);

        assertEquals(300.00, bill.getRoomCharges(), 0.01); // 3 * $100
        assertEquals(30.00, bill.getServiceCharge(), 0.01); // 10% of 300
        assertEquals(24.00, bill.getVat(), 0.01);           // 8% of 300
        assertEquals(354.00, bill.getTotalAmount(), 0.01);  // 300 + 30 + 24
    }

    @Test
    @DisplayName("TC30: Should create bill with correct charges for Deluxe Ocean Suite")
    void testCreateBill_DeluxeOceanSuite_5Nights() {
        Reservation reservation = createReservation(RoomType.DELUXE_OCEAN_SUITE, 5);
        Bill bill = billFactory.createBill(reservation);

        assertEquals(1250.00, bill.getRoomCharges(), 0.01); // 5 * $250
        assertEquals(125.00, bill.getServiceCharge(), 0.01);
        assertEquals(100.00, bill.getVat(), 0.01);
        assertEquals(1475.00, bill.getTotalAmount(), 0.01);
    }

    @Test
    @DisplayName("TC31: Should create bill with correct charges for Family Suite")
    void testCreateBill_FamilySuite_7Nights() {
        Reservation reservation = createReservation(RoomType.FAMILY_SUITE, 7);
        Bill bill = billFactory.createBill(reservation);

        assertEquals(2100.00, bill.getRoomCharges(), 0.01); // 7 * $300
        assertEquals(210.00, bill.getServiceCharge(), 0.01);
        assertEquals(168.00, bill.getVat(), 0.01);
        assertEquals(2478.00, bill.getTotalAmount(), 0.01);
    }

    @Test
    @DisplayName("TC32: Should generate unique invoice numbers")
    void testCreateBill_ShouldGenerateUniqueInvoiceNumbers() {
        Reservation res1 = createReservation(RoomType.SINGLE, 1);
        Reservation res2 = createReservation(RoomType.DOUBLE, 2);

        Bill bill1 = billFactory.createBill(res1);
        Bill bill2 = billFactory.createBill(res2);

        assertNotEquals(bill1.getInvoiceNumber(), bill2.getInvoiceNumber());
    }

    @Test
    @DisplayName("TC33: Should set initial payment status to PENDING")
    void testCreateBill_InitialPaymentStatus_ShouldBePending() {
        Reservation reservation = createReservation(RoomType.DOUBLE, 2);
        Bill bill = billFactory.createBill(reservation);

        assertEquals(PaymentStatus.PENDING, bill.getPaymentStatus());
    }

    @Test
    @DisplayName("TC34: Should handle 1-night stay correctly")
    void testCreateBill_OneNight_ShouldCalculateCorrectly() {
        Reservation reservation = createReservation(RoomType.DOUBLE, 1);
        Bill bill = billFactory.createBill(reservation);

        assertEquals(150.00, bill.getRoomCharges(), 0.01);
        assertEquals(15.00, bill.getServiceCharge(), 0.01);
        assertEquals(12.00, bill.getVat(), 0.01);
        assertEquals(177.00, bill.getTotalAmount(), 0.01);
    }
}
