package com.oceanview.resort.controller;

import com.oceanview.resort.dto.DashboardDTO;
import com.oceanview.resort.dto.ReservationDTO;
import com.oceanview.resort.exception.BookingConflictException;
import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.enums.ReservationStatus;
import com.oceanview.resort.model.enums.RoomType;
import com.oceanview.resort.service.ReservationService;
import com.oceanview.resort.service.RoomService;
import jakarta.validation.Valid;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import java.util.List;

/**
 * Controller for reservation management pages.
 * Handles add reservation form, reservation profile view, and status updates.
 */
@Controller
@RequestMapping("/reservations")
public class ReservationController {

    private final ReservationService reservationService;
    private final RoomService roomService;

    public ReservationController(ReservationService reservationService,
                                 RoomService roomService) {
        this.reservationService = reservationService;
        this.roomService = roomService;
    }

    @GetMapping("/add")
    public String showAddForm(Model model) {
        model.addAttribute("reservationDTO", new ReservationDTO());
        model.addAttribute("roomTypes", RoomType.values());
        return "add-reservation";
    }

    @PostMapping("/add")
    public String addReservation(@Valid @ModelAttribute("reservationDTO") ReservationDTO dto,
                                 BindingResult result,
                                 Model model,
                                 RedirectAttributes redirectAttributes) {
        if (result.hasErrors()) {
            model.addAttribute("roomTypes", RoomType.values());
            return "add-reservation";
        }

        try {
            Reservation reservation = reservationService.createReservation(dto);
            redirectAttributes.addFlashAttribute("success",
                    "Reservation " + reservation.getReservationNumber() + " created successfully!");
            return "redirect:/reservations/profile/" + reservation.getReservationNumber();
        } catch (BookingConflictException e) {
            model.addAttribute("conflictError", e.getMessage());
            model.addAttribute("roomTypes", RoomType.values());
            return "add-reservation";
        } catch (IllegalArgumentException e) {
            model.addAttribute("dateError", e.getMessage());
            model.addAttribute("roomTypes", RoomType.values());
            return "add-reservation";
        }
    }

    @GetMapping("/profile/{reservationNumber}")
    public String viewProfile(@PathVariable String reservationNumber, Model model) {
        Reservation reservation = reservationService.getByReservationNumber(reservationNumber);
        model.addAttribute("reservation", reservation);
        return "reservation-profile";
    }

    @PostMapping("/status/{reservationNumber}")
    public String updateStatus(@PathVariable String reservationNumber,
                               @RequestParam ReservationStatus status,
                               RedirectAttributes redirectAttributes) {
        reservationService.updateStatus(reservationNumber, status);
        redirectAttributes.addFlashAttribute("success", "Status updated to " + status.getDisplayName());
        return "redirect:/reservations/profile/" + reservationNumber;
    }

    @PostMapping("/cancel/{reservationNumber}")
    public String cancelReservation(@PathVariable String reservationNumber,
                                    RedirectAttributes redirectAttributes) {
        reservationService.cancelReservation(reservationNumber);
        redirectAttributes.addFlashAttribute("success", "Reservation cancelled successfully.");
        return "redirect:/dashboard";
    }

    @GetMapping("/search")
    public String searchReservations(@RequestParam(required = false) String query, Model model) {
        DashboardDTO dashboard = new DashboardDTO();
        dashboard.setTotalReservations(reservationService.getTotalReservationCount());
        dashboard.setCheckInsToday(reservationService.getCheckInsTodayCount());
        dashboard.setCheckOutsToday(reservationService.getCheckOutsTodayCount());
        dashboard.setAvailableRooms(roomService.getAvailableRoomCount());
        dashboard.setTotalRooms(roomService.getTotalRoomCount());

        if (query != null && !query.trim().isEmpty()) {
            List<Reservation> results = reservationService.searchByGuestName(query);
            dashboard.setRecentReservations(results);
            model.addAttribute("query", query);
        } else {
            dashboard.setRecentReservations(reservationService.getRecentReservations());
        }

        model.addAttribute("dashboard", dashboard);
        return "dashboard";
    }
}
