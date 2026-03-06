package com.oceanview.resort.controller.api;

import com.oceanview.resort.dto.BillDTO;
import com.oceanview.resort.dto.ReservationDTO;
import com.oceanview.resort.exception.BookingConflictException;
import com.oceanview.resort.exception.ResourceNotFoundException;
import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.enums.ReservationStatus;
import com.oceanview.resort.service.BillingService;
import com.oceanview.resort.service.ReservationService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * RESTful API Controller for distributed web service access.
 * Provides JSON endpoints for external systems to interact with the reservation system.
 * This fulfills the "distributed application with web services" requirement.
 *
 * Design Patterns used:
 * - MVC Pattern: Separates API logic from business logic (services) and data (repositories)
 * - DTO Pattern: Uses DTOs to transfer data between layers
 * - Repository Pattern: Data access abstracted through repository interfaces
 */
@RestController
@RequestMapping("/api/v1")
public class ReservationApiController {

    private final ReservationService reservationService;
    private final BillingService billingService;

    public ReservationApiController(ReservationService reservationService,
                                     BillingService billingService) {
        this.reservationService = reservationService;
        this.billingService = billingService;
    }

    /**
     * GET /api/v1/reservations - Retrieve all reservations
     */
    @GetMapping("/reservations")
    public ResponseEntity<List<Reservation>> getAllReservations() {
        return ResponseEntity.ok(reservationService.getAllReservations());
    }

    /**
     * GET /api/v1/reservations/{number} - Retrieve a specific reservation
     */
    @GetMapping("/reservations/{reservationNumber}")
    public ResponseEntity<Reservation> getReservation(@PathVariable String reservationNumber) {
        Reservation reservation = reservationService.getByReservationNumber(reservationNumber);
        return ResponseEntity.ok(reservation);
    }

    /**
     * POST /api/v1/reservations - Create a new reservation
     */
    @PostMapping("/reservations")
    public ResponseEntity<Reservation> createReservation(@Valid @RequestBody ReservationDTO dto) {
        Reservation reservation = reservationService.createReservation(dto);
        return ResponseEntity.status(HttpStatus.CREATED).body(reservation);
    }

    /**
     * PUT /api/v1/reservations/{number} - Update a reservation
     */
    @PutMapping("/reservations/{reservationNumber}")
    public ResponseEntity<Reservation> updateReservation(
            @PathVariable String reservationNumber,
            @Valid @RequestBody ReservationDTO dto) {
        Reservation updated = reservationService.updateReservation(reservationNumber, dto);
        return ResponseEntity.ok(updated);
    }

    /**
     * PATCH /api/v1/reservations/{number}/status - Update reservation status
     */
    @PatchMapping("/reservations/{reservationNumber}/status")
    public ResponseEntity<Reservation> updateStatus(
            @PathVariable String reservationNumber,
            @RequestParam ReservationStatus status) {
        Reservation updated = reservationService.updateStatus(reservationNumber, status);
        return ResponseEntity.ok(updated);
    }

    /**
     * DELETE /api/v1/reservations/{number} - Cancel a reservation
     */
    @DeleteMapping("/reservations/{reservationNumber}")
    public ResponseEntity<Map<String, String>> cancelReservation(@PathVariable String reservationNumber) {
        reservationService.cancelReservation(reservationNumber);
        Map<String, String> response = new HashMap<>();
        response.put("message", "Reservation " + reservationNumber + " cancelled successfully");
        return ResponseEntity.ok(response);
    }

    /**
     * GET /api/v1/reservations/search?name={name} - Search reservations by guest name
     */
    @GetMapping("/reservations/search")
    public ResponseEntity<List<Reservation>> searchReservations(@RequestParam String name) {
        return ResponseEntity.ok(reservationService.searchByGuestName(name));
    }

    /**
     * GET /api/v1/billing/{reservationNumber} - Get or generate bill for a reservation
     */
    @GetMapping("/billing/{reservationNumber}")
    public ResponseEntity<BillDTO> getBill(@PathVariable String reservationNumber) {
        BillDTO bill = billingService.getOrGenerateBillDTO(reservationNumber);
        return ResponseEntity.ok(bill);
    }

    /**
     * GET /api/v1/stats - Get dashboard statistics
     */
    @GetMapping("/stats")
    public ResponseEntity<Map<String, Object>> getStatistics() {
        Map<String, Object> stats = new HashMap<>();
        stats.put("totalReservations", reservationService.getTotalReservationCount());
        stats.put("checkInsToday", reservationService.getCheckInsTodayCount());
        stats.put("checkOutsToday", reservationService.getCheckOutsTodayCount());
        return ResponseEntity.ok(stats);
    }

    /**
     * Exception handler for resource not found errors (returns 404).
     */
    @ExceptionHandler(ResourceNotFoundException.class)
    public ResponseEntity<Map<String, String>> handleNotFound(ResourceNotFoundException e) {
        Map<String, String> error = new HashMap<>();
        error.put("error", e.getMessage());
        return ResponseEntity.status(HttpStatus.NOT_FOUND).body(error);
    }

    /**
     * Exception handler for booking conflict errors (returns 409).
     */
    @ExceptionHandler(BookingConflictException.class)
    public ResponseEntity<Map<String, String>> handleConflict(BookingConflictException e) {
        Map<String, String> error = new HashMap<>();
        error.put("error", e.getMessage());
        return ResponseEntity.status(HttpStatus.CONFLICT).body(error);
    }

    /**
     * Exception handler for validation and other errors (returns 400).
     */
    @ExceptionHandler(Exception.class)
    public ResponseEntity<Map<String, String>> handleException(Exception e) {
        Map<String, String> error = new HashMap<>();
        error.put("error", e.getMessage());
        return ResponseEntity.badRequest().body(error);
    }
}
