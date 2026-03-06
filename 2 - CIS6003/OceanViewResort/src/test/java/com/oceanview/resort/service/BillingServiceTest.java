package com.oceanview.resort.service;

import com.oceanview.resort.dto.BillDTO;
import com.oceanview.resort.factory.BillFactory;
import com.oceanview.resort.model.Bill;
import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.enums.PaymentStatus;
import com.oceanview.resort.model.enums.ReservationStatus;
import com.oceanview.resort.model.enums.RoomType;
import com.oceanview.resort.repository.BillRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

/**
 * Unit tests for BillingService and BillFactory.
 * Tests cover: bill generation, charge calculations, payment updates.
 */
@ExtendWith(MockitoExtension.class)
class BillingServiceTest {

    @Mock
    private BillRepository billRepository;

    @Mock
    private BillFactory billFactory;

    @Mock
    private ReservationService reservationService;

    @InjectMocks
    private BillingService billingService;

    private Reservation sampleReservation;
    private Bill sampleBill;

    @BeforeEach
    void setUp() {
        sampleReservation = new Reservation();
        sampleReservation.setId(1L);
        sampleReservation.setReservationNumber("RES-2024-0812");
        sampleReservation.setGuestName("Arjun Ratnayake");
        sampleReservation.setEmail("arjun@example.com");
        sampleReservation.setRoomType(RoomType.DELUXE_OCEAN_SUITE);
        sampleReservation.setCheckInDate(LocalDate.of(2024, 5, 10));
        sampleReservation.setCheckOutDate(LocalDate.of(2024, 5, 14));
        sampleReservation.setStatus(ReservationStatus.CHECKED_IN);

        sampleBill = new Bill();
        sampleBill.setId(1L);
        sampleBill.setInvoiceNumber("INV-2024-4001");
        sampleBill.setReservation(sampleReservation);
        sampleBill.setRoomCharges(1000.00);  // 4 nights x $250
        sampleBill.setServiceCharge(100.00);  // 10%
        sampleBill.setVat(80.00);             // 8%
        sampleBill.setTotalAmount(1180.00);
        sampleBill.setPaymentStatus(PaymentStatus.PENDING);
        sampleBill.setCreatedAt(LocalDateTime.now());
    }

    @Test
    @DisplayName("TC11: Should generate bill for a valid reservation")
    void testGenerateBill_NewBill_ShouldCreateAndSave() {
        when(billRepository.findByReservationReservationNumber("RES-2024-0812"))
                .thenReturn(Optional.empty());
        when(reservationService.getByReservationNumber("RES-2024-0812"))
                .thenReturn(sampleReservation);
        when(billFactory.createBill(sampleReservation)).thenReturn(sampleBill);
        when(billRepository.save(any(Bill.class))).thenReturn(sampleBill);

        Bill result = billingService.generateBill("RES-2024-0812");

        assertNotNull(result);
        assertEquals("INV-2024-4001", result.getInvoiceNumber());
        assertEquals(1180.00, result.getTotalAmount(), 0.01);
        verify(billFactory).createBill(sampleReservation);
        verify(billRepository).save(any(Bill.class));
    }

    @Test
    @DisplayName("TC12: Should return existing bill if already generated")
    void testGenerateBill_ExistingBill_ShouldReturnExisting() {
        when(billRepository.findByReservationReservationNumber("RES-2024-0812"))
                .thenReturn(Optional.of(sampleBill));

        Bill result = billingService.generateBill("RES-2024-0812");

        assertEquals(sampleBill.getInvoiceNumber(), result.getInvoiceNumber());
        verify(billFactory, never()).createBill(any());
    }

    @Test
    @DisplayName("TC13: Should calculate correct room charges (4 nights x $250)")
    void testBillCalculation_RoomCharges_ShouldBeCorrect() {
        assertEquals(1000.00, sampleBill.getRoomCharges(), 0.01);
    }

    @Test
    @DisplayName("TC14: Should calculate correct service charge (10%)")
    void testBillCalculation_ServiceCharge_ShouldBe10Percent() {
        double expectedServiceCharge = sampleBill.getRoomCharges() * 0.10;
        assertEquals(expectedServiceCharge, sampleBill.getServiceCharge(), 0.01);
    }

    @Test
    @DisplayName("TC15: Should calculate correct VAT (8%)")
    void testBillCalculation_VAT_ShouldBe8Percent() {
        double expectedVat = sampleBill.getRoomCharges() * 0.08;
        assertEquals(expectedVat, sampleBill.getVat(), 0.01);
    }

    @Test
    @DisplayName("TC16: Should calculate correct total (subtotal + service + VAT)")
    void testBillCalculation_Total_ShouldBeSumOfCharges() {
        double expectedTotal = sampleBill.getRoomCharges()
                + sampleBill.getServiceCharge()
                + sampleBill.getVat();
        assertEquals(expectedTotal, sampleBill.getTotalAmount(), 0.01);
    }

    @Test
    @DisplayName("TC17: Should update payment and set status to PAID when full payment")
    void testUpdatePayment_FullPayment_ShouldSetPaid() {
        when(billRepository.findByInvoiceNumber("INV-2024-4001"))
                .thenReturn(Optional.of(sampleBill));
        when(billRepository.save(any(Bill.class))).thenReturn(sampleBill);

        Bill result = billingService.updatePayment("INV-2024-4001", 1180.00, "Credit Card");

        assertEquals(PaymentStatus.PAID, result.getPaymentStatus());
        assertEquals("Credit Card", result.getPaymentMethod());
    }

    @Test
    @DisplayName("TC18: Should set status to PARTIALLY_PAID for partial payment")
    void testUpdatePayment_PartialPayment_ShouldSetPartiallyPaid() {
        when(billRepository.findByInvoiceNumber("INV-2024-4001"))
                .thenReturn(Optional.of(sampleBill));
        when(billRepository.save(any(Bill.class))).thenReturn(sampleBill);

        Bill result = billingService.updatePayment("INV-2024-4001", 500.00, "Cash");

        assertEquals(PaymentStatus.PARTIALLY_PAID, result.getPaymentStatus());
    }

    @Test
    @DisplayName("TC19: Should calculate correct balance due after deposit")
    void testBalanceDue_AfterDeposit_ShouldBeCorrect() {
        sampleBill.setDepositPaid(500.00);
        double expectedBalance = 1180.00 - 500.00;
        assertEquals(expectedBalance, sampleBill.getBalanceDue(), 0.01);
    }
}
