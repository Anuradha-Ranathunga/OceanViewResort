package com.oceanview.resort.repository;

import com.oceanview.resort.model.Bill;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.Optional;

/**
 * Repository interface for Bill entity operations.
 */
@Repository
public interface BillRepository extends JpaRepository<Bill, Long> {
    Optional<Bill> findByInvoiceNumber(String invoiceNumber);
    Optional<Bill> findByReservationId(Long reservationId);
    Optional<Bill> findByReservationReservationNumber(String reservationNumber);
}
