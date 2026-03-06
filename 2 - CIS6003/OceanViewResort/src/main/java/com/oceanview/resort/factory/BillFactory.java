package com.oceanview.resort.factory;

import com.oceanview.resort.model.Bill;
import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.enums.PaymentStatus;
import com.oceanview.resort.repository.BillRepository;
import jakarta.annotation.PostConstruct;
import org.springframework.stereotype.Component;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.concurrent.atomic.AtomicLong;

/**
 * Factory Design Pattern implementation for creating Bill objects.
 * Centralizes the bill creation logic including charge calculations.
 *
 * Service Charge: 10% of room charges
 * VAT (Tourism VAT): 8% of room charges
 */
@Component
public class BillFactory {

    private static final double SERVICE_CHARGE_RATE = 0.10;
    private static final double VAT_RATE = 0.08;
    private AtomicLong invoiceCounter;
    private final BillRepository billRepository;

    public BillFactory(BillRepository billRepository) {
        this.billRepository = billRepository;
    }

    @PostConstruct
    public void init() {
        // Initialize counter from existing data to avoid duplicate invoice numbers after restart
        long existingCount = billRepository.count();
        invoiceCounter = new AtomicLong(4000 + existingCount);
    }

    /**
     * Creates a new Bill for the given reservation with calculated charges.
     *
     * @param reservation The reservation to generate a bill for
     * @return A fully populated Bill object
     */
    public Bill createBill(Reservation reservation) {
        Bill bill = new Bill();

        bill.setInvoiceNumber(generateInvoiceNumber());
        bill.setReservation(reservation);

        double ratePerNight = reservation.getRoomType().getBaseRate();
        long nights = reservation.getNumberOfNights();
        double roomCharges = ratePerNight * nights;

        double serviceCharge = roomCharges * SERVICE_CHARGE_RATE;
        double vat = roomCharges * VAT_RATE;
        double totalAmount = roomCharges + serviceCharge + vat;

        bill.setRoomCharges(roomCharges);
        bill.setServiceCharge(serviceCharge);
        bill.setVat(vat);
        bill.setTotalAmount(totalAmount);
        bill.setPaymentStatus(PaymentStatus.PENDING);

        return bill;
    }

    /**
     * Generates a unique invoice number with format INV-YYYY-XXXX.
     */
    private String generateInvoiceNumber() {
        String year = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyy"));
        long counter = invoiceCounter.incrementAndGet();
        return String.format("INV-%s-%04d", year, counter);
    }

    public static double getServiceChargeRate() {
        return SERVICE_CHARGE_RATE;
    }

    public static double getVatRate() {
        return VAT_RATE;
    }
}
