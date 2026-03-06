package com.oceanview.resort.service;

import com.oceanview.resort.dto.BillDTO;
import com.oceanview.resort.exception.ResourceNotFoundException;
import com.oceanview.resort.factory.BillFactory;
import com.oceanview.resort.model.Bill;
import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.enums.PaymentStatus;
import com.oceanview.resort.repository.BillRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.time.format.DateTimeFormatter;

/**
 * Service class for billing operations.
 * Uses the Factory pattern (BillFactory) to create Bill objects.
 */
@Service
@Transactional
public class BillingService {

    private final BillRepository billRepository;
    private final BillFactory billFactory;
    private final ReservationService reservationService;

    public BillingService(BillRepository billRepository,
                          BillFactory billFactory,
                          ReservationService reservationService) {
        this.billRepository = billRepository;
        this.billFactory = billFactory;
        this.reservationService = reservationService;
    }

    /**
     * Generates a bill for the given reservation number.
     * If a bill already exists, returns the existing one.
     * Uses BillFactory (Factory Pattern) to create new bills.
     */
    public Bill generateBill(String reservationNumber) {
        return billRepository.findByReservationReservationNumber(reservationNumber)
                .orElseGet(() -> {
                    Reservation reservation = reservationService.getByReservationNumber(reservationNumber);
                    Bill bill = billFactory.createBill(reservation);
                    return billRepository.save(bill);
                });
    }

    /**
     * Retrieves a bill by reservation number and converts to DTO.
     */
    @Transactional(readOnly = true)
    public BillDTO getBillByReservationNumber(String reservationNumber) {
        Bill bill = billRepository.findByReservationReservationNumber(reservationNumber)
                .orElseThrow(() -> new ResourceNotFoundException("Bill", "reservationNumber", reservationNumber));
        return convertToDTO(bill);
    }

    /**
     * Retrieves or generates a bill, returning it as DTO.
     */
    public BillDTO getOrGenerateBillDTO(String reservationNumber) {
        Bill bill = generateBill(reservationNumber);
        return convertToDTO(bill);
    }

    /**
     * Updates payment information for a bill.
     */
    public Bill updatePayment(String invoiceNumber, double depositPaid, String paymentMethod) {
        Bill bill = billRepository.findByInvoiceNumber(invoiceNumber)
                .orElseThrow(() -> new ResourceNotFoundException("Bill", "invoiceNumber", invoiceNumber));

        bill.setDepositPaid(depositPaid);
        bill.setPaymentMethod(paymentMethod);

        if (depositPaid >= bill.getTotalAmount()) {
            bill.setPaymentStatus(PaymentStatus.PAID);
        } else if (depositPaid > 0) {
            bill.setPaymentStatus(PaymentStatus.PARTIALLY_PAID);
        }

        return billRepository.save(bill);
    }

    /**
     * Converts a Bill entity to BillDTO for presentation.
     */
    private BillDTO convertToDTO(Bill bill) {
        BillDTO dto = new BillDTO();
        Reservation res = bill.getReservation();

        dto.setInvoiceNumber(bill.getInvoiceNumber());
        dto.setReservationNumber(res.getReservationNumber());
        dto.setGuestName(res.getGuestName());
        dto.setEmail(res.getEmail());
        dto.setRoomType(res.getRoomType().getDisplayName());
        dto.setRoomNumber(res.getRoom() != null ? res.getRoom().getRoomNumber() : "N/A");
        dto.setStayDuration(res.getCheckInDate() + " — " + res.getCheckOutDate());
        dto.setTotalNights(res.getNumberOfNights());
        dto.setRatePerNight(res.getRoomType().getBaseRate());
        dto.setRoomCharges(bill.getRoomCharges());
        dto.setServiceCharge(bill.getServiceCharge());
        dto.setVat(bill.getVat());
        dto.setTotalAmount(bill.getTotalAmount());
        dto.setDepositPaid(bill.getDepositPaid());
        dto.setBalanceDue(bill.getBalanceDue());
        dto.setPaymentStatus(bill.getPaymentStatus().getDisplayName());
        dto.setPaymentMethod(bill.getPaymentMethod() != null ? bill.getPaymentMethod() : "Pending");

        if (bill.getCreatedAt() != null) {
            dto.setCreatedDate(bill.getCreatedAt().format(DateTimeFormatter.ofPattern("dd MMM yyyy")));
        }

        return dto;
    }
}
