package com.oceanview.resort.repository;

import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.enums.ReservationStatus;
import com.oceanview.resort.model.enums.RoomType;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import java.time.LocalDate;
import java.util.List;
import java.util.Optional;

/**
 * Repository interface for Reservation entity operations.
 */
@Repository
public interface ReservationRepository extends JpaRepository<Reservation, Long> {

    Optional<Reservation> findByReservationNumber(String reservationNumber);

    List<Reservation> findByStatus(ReservationStatus status);

    List<Reservation> findByGuestNameContainingIgnoreCase(String guestName);

    List<Reservation> findAllByOrderByCreatedAtDesc();

    List<Reservation> findTop10ByOrderByCreatedAtDesc();

    @Query("SELECT r FROM Reservation r WHERE r.checkInDate = :date AND r.status = 'CONFIRMED'")
    List<Reservation> findCheckInsToday(@Param("date") LocalDate date);

    @Query("SELECT r FROM Reservation r WHERE r.checkOutDate = :date AND r.status = 'CHECKED_IN'")
    List<Reservation> findCheckOutsToday(@Param("date") LocalDate date);

    @Query("SELECT r FROM Reservation r WHERE r.roomType = :roomType " +
           "AND r.status IN ('CONFIRMED', 'CHECKED_IN') " +
           "AND r.checkInDate < :checkOut AND r.checkOutDate > :checkIn")
    List<Reservation> findConflictingReservations(
            @Param("roomType") RoomType roomType,
            @Param("checkIn") LocalDate checkIn,
            @Param("checkOut") LocalDate checkOut);

    @Query("SELECT r FROM Reservation r WHERE r.guestName LIKE %:keyword% " +
           "OR r.reservationNumber LIKE %:keyword%")
    List<Reservation> searchReservations(@Param("keyword") String keyword);

    long countByStatus(ReservationStatus status);
}
