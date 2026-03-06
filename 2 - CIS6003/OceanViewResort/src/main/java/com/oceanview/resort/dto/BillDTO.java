package com.oceanview.resort.dto;

/**
 * Data Transfer Object for billing information display.
 */
public class BillDTO {

    private String invoiceNumber;
    private String reservationNumber;
    private String guestName;
    private String email;
    private String roomType;
    private String roomNumber;
    private String stayDuration;
    private long totalNights;
    private double ratePerNight;
    private double roomCharges;
    private double serviceCharge;
    private double vat;
    private double totalAmount;
    private double depositPaid;
    private double balanceDue;
    private String paymentStatus;
    private String paymentMethod;
    private String createdDate;

    public BillDTO() {}

    // Getters and Setters
    public String getInvoiceNumber() { return invoiceNumber; }
    public void setInvoiceNumber(String invoiceNumber) { this.invoiceNumber = invoiceNumber; }

    public String getReservationNumber() { return reservationNumber; }
    public void setReservationNumber(String reservationNumber) { this.reservationNumber = reservationNumber; }

    public String getGuestName() { return guestName; }
    public void setGuestName(String guestName) { this.guestName = guestName; }

    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }

    public String getRoomType() { return roomType; }
    public void setRoomType(String roomType) { this.roomType = roomType; }

    public String getRoomNumber() { return roomNumber; }
    public void setRoomNumber(String roomNumber) { this.roomNumber = roomNumber; }

    public String getStayDuration() { return stayDuration; }
    public void setStayDuration(String stayDuration) { this.stayDuration = stayDuration; }

    public long getTotalNights() { return totalNights; }
    public void setTotalNights(long totalNights) { this.totalNights = totalNights; }

    public double getRatePerNight() { return ratePerNight; }
    public void setRatePerNight(double ratePerNight) { this.ratePerNight = ratePerNight; }

    public double getRoomCharges() { return roomCharges; }
    public void setRoomCharges(double roomCharges) { this.roomCharges = roomCharges; }

    public double getServiceCharge() { return serviceCharge; }
    public void setServiceCharge(double serviceCharge) { this.serviceCharge = serviceCharge; }

    public double getVat() { return vat; }
    public void setVat(double vat) { this.vat = vat; }

    public double getTotalAmount() { return totalAmount; }
    public void setTotalAmount(double totalAmount) { this.totalAmount = totalAmount; }

    public double getDepositPaid() { return depositPaid; }
    public void setDepositPaid(double depositPaid) { this.depositPaid = depositPaid; }

    public double getBalanceDue() { return balanceDue; }
    public void setBalanceDue(double balanceDue) { this.balanceDue = balanceDue; }

    public String getPaymentStatus() { return paymentStatus; }
    public void setPaymentStatus(String paymentStatus) { this.paymentStatus = paymentStatus; }

    public String getPaymentMethod() { return paymentMethod; }
    public void setPaymentMethod(String paymentMethod) { this.paymentMethod = paymentMethod; }

    public String getCreatedDate() { return createdDate; }
    public void setCreatedDate(String createdDate) { this.createdDate = createdDate; }
}
