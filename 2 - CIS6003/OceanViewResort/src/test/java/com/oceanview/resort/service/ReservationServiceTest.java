package com.oceanview.resort.service;

import com.oceanview.resort.dto.ReservationDTO;
import com.oceanview.resort.exception.ResourceNotFoundException;
import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.enums.ReservationStatus;
import com.oceanview.resort.model.enums.RoomType;
import com.oceanview.resort.observer.LoggingObserver;
import com.oceanview.resort.observer.ReservationNotifier;
import com.oceanview.resort.model.Room;
import com.oceanview.resort.repository.ReservationRepository;
import com.oceanview.resort.repository.RoomRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.*;

/**
 * Unit tests for ReservationService using TDD approach.
 * Tests cover: creation, retrieval, status updates, cancellation, and validation.
 */
@ExtendWith(MockitoExtension.class)
class ReservationServiceTest {

    @Mock
    private ReservationRepository reservationRepository;

    @Mock
    private RoomRepository roomRepository;

    @Mock
    private ReservationNotifier notifier;

    @Mock
    private LoggingObserver loggingObserver;

    @InjectMocks
    private ReservationService reservationService;

    private ReservationDTO validDTO;
    private Reservation sampleReservation;

    @BeforeEach
    void setUp() {
        // Initialize the service (simulates @PostConstruct)
        when(reservationRepository.count()).thenReturn(0L);
        reservationService.init();

        // Prepare valid DTO test data
        validDTO = new ReservationDTO();
        validDTO.setGuestName("Samantha Perera");
        validDTO.setAddress("No. 45, Lighthouse Street, Galle");
        validDTO.setContactNumber("+94 77 123 4567");
        validDTO.setEmail("samantha@example.com");
        validDTO.setRoomType(RoomType.DELUXE_OCEAN_VIEW);
        validDTO.setCheckInDate(LocalDate.now().plusDays(1));
        validDTO.setCheckOutDate(LocalDate.now().plusDays(5));

        // Prepare sample reservation entity
        sampleReservation = new Reservation();
        sampleReservation.setId(1L);
        sampleReservation.setReservationNumber("RES-2024-8801");
        sampleReservation.setGuestName("Samantha Perera");
        sampleReservation.setAddress("No. 45, Lighthouse Street, Galle");
        sampleReservation.setContactNumber("+94 77 123 4567");
        sampleReservation.setRoomType(RoomType.DELUXE_OCEAN_VIEW);
        sampleReservation.setCheckInDate(LocalDate.now().plusDays(1));
        sampleReservation.setCheckOutDate(LocalDate.now().plusDays(5));
        sampleReservation.setStatus(ReservationStatus.CONFIRMED);
    }

    @Test
    @DisplayName("TC01: Should create a new reservation with valid data")
    void testCreateReservation_WithValidData_ShouldSucceed() {
        when(reservationRepository.findConflictingReservations(any(), any(), any()))
                .thenReturn(new ArrayList<>());
        when(roomRepository.findByRoomType(any())).thenReturn(List.of(new Room()));
        when(roomRepository.findByRoomTypeAndIsAvailableTrue(any())).thenReturn(List.of(new Room()));
        when(reservationRepository.save(any(Reservation.class))).thenReturn(sampleReservation);

        Reservation result = reservationService.createReservation(validDTO);

        assertNotNull(result);
        assertEquals("Samantha Perera", result.getGuestName());
        assertEquals(RoomType.DELUXE_OCEAN_VIEW, result.getRoomType());
        assertEquals(ReservationStatus.CONFIRMED, result.getStatus());
        verify(reservationRepository, times(1)).save(any(Reservation.class));
        verify(notifier, times(1)).notifyReservationCreated(any(Reservation.class));
    }

    @Test
    @DisplayName("TC02: Should reject reservation when check-out is before check-in")
    void testCreateReservation_CheckOutBeforeCheckIn_ShouldThrow() {
        validDTO.setCheckInDate(LocalDate.now().plusDays(5));
        validDTO.setCheckOutDate(LocalDate.now().plusDays(1));

        assertThrows(IllegalArgumentException.class,
                () -> reservationService.createReservation(validDTO));
        verify(reservationRepository, never()).save(any());
    }

    @Test
    @DisplayName("TC03: Should reject reservation when check-in equals check-out")
    void testCreateReservation_SameDates_ShouldThrow() {
        LocalDate sameDate = LocalDate.now().plusDays(3);
        validDTO.setCheckInDate(sameDate);
        validDTO.setCheckOutDate(sameDate);

        assertThrows(IllegalArgumentException.class,
                () -> reservationService.createReservation(validDTO));
    }

    @Test
    @DisplayName("TC04: Should retrieve reservation by reservation number")
    void testGetByReservationNumber_Existing_ShouldReturn() {
        when(reservationRepository.findByReservationNumber("RES-2024-8801"))
                .thenReturn(Optional.of(sampleReservation));

        Reservation result = reservationService.getByReservationNumber("RES-2024-8801");

        assertNotNull(result);
        assertEquals("Samantha Perera", result.getGuestName());
    }

    @Test
    @DisplayName("TC05: Should throw exception for non-existent reservation number")
    void testGetByReservationNumber_NonExistent_ShouldThrow() {
        when(reservationRepository.findByReservationNumber(anyString()))
                .thenReturn(Optional.empty());

        assertThrows(ResourceNotFoundException.class,
                () -> reservationService.getByReservationNumber("RES-9999-0000"));
    }

    @Test
    @DisplayName("TC06: Should update reservation status from CONFIRMED to CHECKED_IN")
    void testUpdateStatus_ConfirmedToCheckedIn_ShouldSucceed() {
        when(reservationRepository.findByReservationNumber("RES-2024-8801"))
                .thenReturn(Optional.of(sampleReservation));
        when(reservationRepository.save(any(Reservation.class))).thenReturn(sampleReservation);

        Reservation result = reservationService.updateStatus("RES-2024-8801", ReservationStatus.CHECKED_IN);

        assertEquals(ReservationStatus.CHECKED_IN, result.getStatus());
        verify(notifier).notifyStatusChanged(any(), eq("Confirmed"), eq("Checked-in"));
    }

    @Test
    @DisplayName("TC07: Should cancel a reservation successfully")
    void testCancelReservation_ShouldSetCancelledStatus() {
        when(reservationRepository.findByReservationNumber("RES-2024-8801"))
                .thenReturn(Optional.of(sampleReservation));
        when(reservationRepository.save(any(Reservation.class))).thenReturn(sampleReservation);

        Reservation result = reservationService.cancelReservation("RES-2024-8801");

        assertEquals(ReservationStatus.CANCELLED, result.getStatus());
        verify(notifier).notifyReservationCancelled(any());
    }

    @Test
    @DisplayName("TC08: Should return recent reservations ordered by creation date")
    void testGetRecentReservations_ShouldReturnList() {
        List<Reservation> mockList = List.of(sampleReservation);
        when(reservationRepository.findTop10ByOrderByCreatedAtDesc()).thenReturn(mockList);

        List<Reservation> results = reservationService.getRecentReservations();

        assertFalse(results.isEmpty());
        assertEquals(1, results.size());
    }

    @Test
    @DisplayName("TC09: Should search reservations by guest name")
    void testSearchByGuestName_ShouldReturnMatches() {
        List<Reservation> mockList = List.of(sampleReservation);
        when(reservationRepository.findByGuestNameContainingIgnoreCase("Samantha"))
                .thenReturn(mockList);

        List<Reservation> results = reservationService.searchByGuestName("Samantha");

        assertEquals(1, results.size());
        assertEquals("Samantha Perera", results.get(0).getGuestName());
    }

    @Test
    @DisplayName("TC10: Should return total reservation count")
    void testGetTotalReservationCount_ShouldReturnCount() {
        when(reservationRepository.count()).thenReturn(25L);

        long count = reservationService.getTotalReservationCount();

        assertEquals(25L, count);
    }
}
