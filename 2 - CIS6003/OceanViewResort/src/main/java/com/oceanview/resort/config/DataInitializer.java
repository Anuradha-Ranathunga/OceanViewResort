package com.oceanview.resort.config;

import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.Room;
import com.oceanview.resort.model.enums.ReservationStatus;
import com.oceanview.resort.model.enums.RoomType;
import com.oceanview.resort.repository.ReservationRepository;
import com.oceanview.resort.repository.RoomRepository;
import com.oceanview.resort.service.UserService;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;
import java.time.LocalDate;
import java.time.LocalDateTime;

/**
 * Initializes the database with sample data on application startup.
 * Creates default users, rooms, and sample reservations for demonstration.
 */
@Component
public class DataInitializer implements CommandLineRunner {

    private final UserService userService;
    private final RoomRepository roomRepository;
    private final ReservationRepository reservationRepository;

    public DataInitializer(UserService userService,
                           RoomRepository roomRepository,
                           ReservationRepository reservationRepository) {
        this.userService = userService;
        this.roomRepository = roomRepository;
        this.reservationRepository = reservationRepository;
    }

    @Override
    public void run(String... args) {
        if (roomRepository.count() == 0) {
            initializeUsers();
            initializeRooms();
            initializeSampleReservations();
        }
    }

    private void initializeUsers() {
        userService.createUser("admin", "admin123", "Admin Staff", "ADMIN");
        userService.createUser("dilshan", "staff123", "Dilshan Silva", "STAFF");
        userService.createUser("amantha", "staff123", "Amantha Perera", "STAFF");
        userService.createUser("chaminda", "staff123", "Chaminda Perera", "MANAGER");
    }

    private void initializeRooms() {
        // Single Rooms (Floor 1)
        for (int i = 1; i <= 15; i++) {
            roomRepository.save(new Room(String.format("%d%02d", 1, i), RoomType.SINGLE, 100.00, 1, 1));
        }
        // Double Rooms (Floor 2)
        for (int i = 1; i <= 20; i++) {
            roomRepository.save(new Room(String.format("%d%02d", 2, i), RoomType.DOUBLE, 150.00, 2, 2));
        }
        // Deluxe Ocean View Rooms (Floor 3)
        for (int i = 1; i <= 20; i++) {
            roomRepository.save(new Room(String.format("%d%02d", 3, i), RoomType.DELUXE_OCEAN_VIEW, 200.00, 3, 3));
        }
        // Deluxe Ocean Suite (Floor 4)
        for (int i = 1; i <= 15; i++) {
            roomRepository.save(new Room(String.format("%d%02d", 4, i), RoomType.DELUXE_OCEAN_SUITE, 250.00, 2, 4));
        }
        // Family Suite (Floor 5)
        for (int i = 1; i <= 10; i++) {
            roomRepository.save(new Room(String.format("%d%02d", 5, i), RoomType.FAMILY_SUITE, 300.00, 5, 5));
        }
    }

    private void initializeSampleReservations() {
        createSampleReservation("RES-8821", "Arjun Wickramasinghe",
                "No. 12, Galle Road, Colombo", "+94 77 123 4567", "arjun@example.com",
                RoomType.DELUXE_OCEAN_SUITE, LocalDate.now(), LocalDate.now().plusDays(4),
                ReservationStatus.CHECKED_IN, null);

        createSampleReservation("RES-8822", "Elena Petrova",
                "45 Red Square, Moscow, Russia", "+7 495 123 4567", "elena@example.com",
                RoomType.DOUBLE, LocalDate.now(), LocalDate.now().plusDays(2),
                ReservationStatus.CONFIRMED, null);

        createSampleReservation("RES-8819", "David Miller",
                "78 Oxford Street, London, UK", "+44 20 7946 0958", "david@example.com",
                RoomType.FAMILY_SUITE, LocalDate.now().minusDays(2), LocalDate.now().plusDays(1),
                ReservationStatus.CHECKED_IN, "Early check-in requested");

        createSampleReservation("RES-8815", "Sarah Jenkins",
                "221 Baker Street, London, UK", "+44 20 7946 0123", "sarah@example.com",
                RoomType.SINGLE, LocalDate.now().minusDays(4), LocalDate.now(),
                ReservationStatus.CHECKED_OUT, null);

        createSampleReservation("RES-8825", "Kenji Tanaka",
                "1-1 Shibuya, Tokyo, Japan", "+81 3 1234 5678", "kenji@example.com",
                RoomType.DELUXE_OCEAN_SUITE, LocalDate.now().plusDays(1), LocalDate.now().plusDays(6),
                ReservationStatus.CONFIRMED, "Anniversary setup - rose petals and champagne on arrival");
    }

    private void createSampleReservation(String resNumber, String guestName, String address,
                                          String contact, String email, RoomType roomType,
                                          LocalDate checkIn, LocalDate checkOut,
                                          ReservationStatus status, String specialRequests) {
        Reservation r = new Reservation();
        r.setReservationNumber(resNumber);
        r.setGuestName(guestName);
        r.setAddress(address);
        r.setContactNumber(contact);
        r.setEmail(email);
        r.setRoomType(roomType);
        r.setCheckInDate(checkIn);
        r.setCheckOutDate(checkOut);
        r.setStatus(status);
        r.setSpecialRequests(specialRequests);
        r.setCreatedAt(LocalDateTime.now());
        r.setUpdatedAt(LocalDateTime.now());
        reservationRepository.save(r);
    }
}
