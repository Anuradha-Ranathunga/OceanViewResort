package com.oceanview.resort.service;

import com.oceanview.resort.dto.ReservationDTO;
import com.oceanview.resort.exception.BookingConflictException;
import com.oceanview.resort.exception.ResourceNotFoundException;
import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.Room;
import com.oceanview.resort.model.enums.ReservationStatus;
import com.oceanview.resort.observer.ReservationNotifier;
import com.oceanview.resort.repository.ReservationRepository;
import com.oceanview.resort.repository.RoomRepository;
import jakarta.annotation.PostConstruct;
import com.oceanview.resort.observer.LoggingObserver;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.List;
import java.util.concurrent.atomic.AtomicLong;

/**
 * Service class for reservation management operations.
 * Implements business logic for creating, updating, and retrieving reservations.
 * Uses the Observer pattern to notify interested parties of reservation events.
 */
@Service
@Transactional
public class ReservationService {

    private final ReservationRepository reservationRepository;
    private final RoomRepository roomRepository;
    private final ReservationNotifier notifier;
    private final LoggingObserver loggingObserver;
    private AtomicLong reservationCounter;

    public ReservationService(ReservationRepository reservationRepository,
                              RoomRepository roomRepository,
                              ReservationNotifier notifier,
                              LoggingObserver loggingObserver) {
        this.reservationRepository = reservationRepository;
        this.roomRepository = roomRepository;
        this.notifier = notifier;
        this.loggingObserver = loggingObserver;
    }

    @PostConstruct
    public void init() {
        notifier.addObserver(loggingObserver);
        // Initialize counter from existing data to avoid duplicate reservation numbers after restart
        long existingCount = reservationRepository.count();
        reservationCounter = new AtomicLong(8800 + existingCount);
    }

    /**
     * Creates a new reservation from DTO data.
     * Validates dates and checks for booking conflicts.
     */
    public Reservation createReservation(ReservationDTO dto) {
        validateDates(dto.getCheckInDate(), dto.getCheckOutDate());
        checkForConflicts(dto);

        Reservation reservation = new Reservation();
        reservation.setReservationNumber(generateReservationNumber());
        reservation.setGuestName(dto.getGuestName());
        reservation.setAddress(dto.getAddress());
        reservation.setContactNumber(dto.getContactNumber());
        reservation.setEmail(dto.getEmail());
        reservation.setRoomType(dto.getRoomType());
        reservation.setCheckInDate(dto.getCheckInDate());
        reservation.setCheckOutDate(dto.getCheckOutDate());
        reservation.setSpecialRequests(dto.getSpecialRequests());
        reservation.setNotes(dto.getNotes());
        reservation.setStatus(ReservationStatus.CONFIRMED);

        // Assign an available room of the requested type
        List<Room> availableRooms = roomRepository.findByRoomTypeAndIsAvailableTrue(dto.getRoomType());
        if (!availableRooms.isEmpty()) {
            Room assignedRoom = availableRooms.get(0);
            assignedRoom.setAvailable(false);
            roomRepository.save(assignedRoom);
            reservation.setRoom(assignedRoom);
        }

        Reservation saved = reservationRepository.save(reservation);
        notifier.notifyReservationCreated(saved);
        return saved;
    }

    /**
     * Retrieves a reservation by its unique reservation number.
     */
    @Transactional(readOnly = true)
    public Reservation getByReservationNumber(String reservationNumber) {
        return reservationRepository.findByReservationNumber(reservationNumber)
                .orElseThrow(() -> new ResourceNotFoundException("Reservation", "number", reservationNumber));
    }

    /**
     * Retrieves a reservation by its database ID.
     */
    @Transactional(readOnly = true)
    public Reservation getById(Long id) {
        return reservationRepository.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Reservation", "id", id));
    }

    /**
     * Returns the most recent reservations for dashboard display.
     */
    @Transactional(readOnly = true)
    public List<Reservation> getRecentReservations() {
        return reservationRepository.findTop10ByOrderByCreatedAtDesc();
    }

    /**
     * Returns all reservations ordered by creation date.
     */
    @Transactional(readOnly = true)
    public List<Reservation> getAllReservations() {
        return reservationRepository.findAllByOrderByCreatedAtDesc();
    }

    /**
     * Searches reservations by guest name.
     */
    @Transactional(readOnly = true)
    public List<Reservation> searchByGuestName(String name) {
        return reservationRepository.findByGuestNameContainingIgnoreCase(name);
    }

    /**
     * Updates the status of a reservation (e.g., CONFIRMED -> CHECKED_IN).
     * Releases the assigned room when status changes to CHECKED_OUT.
     */
    public Reservation updateStatus(String reservationNumber, ReservationStatus newStatus) {
        Reservation reservation = getByReservationNumber(reservationNumber);
        String oldStatus = reservation.getStatus().getDisplayName();
        reservation.setStatus(newStatus);

        // Release room when guest checks out
        if (newStatus == ReservationStatus.CHECKED_OUT && reservation.getRoom() != null) {
            Room room = reservation.getRoom();
            room.setAvailable(true);
            roomRepository.save(room);
        }

        Reservation updated = reservationRepository.save(reservation);
        notifier.notifyStatusChanged(updated, oldStatus, newStatus.getDisplayName());
        return updated;
    }

    /**
     * Cancels a reservation and releases the assigned room.
     */
    public Reservation cancelReservation(String reservationNumber) {
        Reservation reservation = getByReservationNumber(reservationNumber);
        reservation.setStatus(ReservationStatus.CANCELLED);

        // Release room when reservation is cancelled
        if (reservation.getRoom() != null) {
            Room room = reservation.getRoom();
            room.setAvailable(true);
            roomRepository.save(room);
        }

        Reservation cancelled = reservationRepository.save(reservation);
        notifier.notifyReservationCancelled(cancelled);
        return cancelled;
    }

    /**
     * Updates reservation details from DTO.
     */
    public Reservation updateReservation(String reservationNumber, ReservationDTO dto) {
        Reservation reservation = getByReservationNumber(reservationNumber);
        reservation.setGuestName(dto.getGuestName());
        reservation.setAddress(dto.getAddress());
        reservation.setContactNumber(dto.getContactNumber());
        reservation.setEmail(dto.getEmail());
        reservation.setRoomType(dto.getRoomType());
        reservation.setCheckInDate(dto.getCheckInDate());
        reservation.setCheckOutDate(dto.getCheckOutDate());
        reservation.setSpecialRequests(dto.getSpecialRequests());
        reservation.setNotes(dto.getNotes());
        return reservationRepository.save(reservation);
    }

    /**
     * Returns count of check-ins for today.
     */
    @Transactional(readOnly = true)
    public long getCheckInsTodayCount() {
        return reservationRepository.findCheckInsToday(LocalDate.now()).size();
    }

    /**
     * Returns count of check-outs for today.
     */
    @Transactional(readOnly = true)
    public long getCheckOutsTodayCount() {
        return reservationRepository.findCheckOutsToday(LocalDate.now()).size();
    }

    /**
     * Returns total reservation count.
     */
    @Transactional(readOnly = true)
    public long getTotalReservationCount() {
        return reservationRepository.count();
    }

    private void validateDates(LocalDate checkIn, LocalDate checkOut) {
        if (checkOut.isBefore(checkIn) || checkOut.isEqual(checkIn)) {
            throw new IllegalArgumentException("Check-out date must be after check-in date");
        }
    }

    private void checkForConflicts(ReservationDTO dto) {
        List<Reservation> conflicts = reservationRepository.findConflictingReservations(
                dto.getRoomType(), dto.getCheckInDate(), dto.getCheckOutDate());
        long totalRoomsOfType = roomRepository.findByRoomType(dto.getRoomType()).size();
        if (conflicts.size() >= totalRoomsOfType) {
            throw new BookingConflictException(
                    "No rooms of type " + dto.getRoomType().getDisplayName() +
                    " available for selected dates. Please check availability or select a different room type.");
        }
    }

    private String generateReservationNumber() {
        String year = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyy"));
        long counter = reservationCounter.incrementAndGet();
        return String.format("RES-%s-%04d", year, counter);
    }
}
