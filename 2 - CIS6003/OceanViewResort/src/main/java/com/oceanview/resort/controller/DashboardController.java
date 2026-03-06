package com.oceanview.resort.controller;

import com.oceanview.resort.dto.DashboardDTO;
import com.oceanview.resort.model.User;
import com.oceanview.resort.service.ReservationService;
import com.oceanview.resort.service.RoomService;
import com.oceanview.resort.service.UserService;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;

/**
 * Controller for the main dashboard page.
 * Aggregates statistics and recent reservation data for display.
 */
@Controller
public class DashboardController {

    private final ReservationService reservationService;
    private final RoomService roomService;
    private final UserService userService;

    public DashboardController(ReservationService reservationService,
                               RoomService roomService,
                               UserService userService) {
        this.reservationService = reservationService;
        this.roomService = roomService;
        this.userService = userService;
    }

    @GetMapping("/dashboard")
    public String dashboard(Model model, Authentication authentication) {
        DashboardDTO dashboard = new DashboardDTO();
        dashboard.setTotalReservations(reservationService.getTotalReservationCount());
        dashboard.setCheckInsToday(reservationService.getCheckInsTodayCount());
        dashboard.setCheckOutsToday(reservationService.getCheckOutsTodayCount());
        dashboard.setAvailableRooms(roomService.getAvailableRoomCount());
        dashboard.setTotalRooms(roomService.getTotalRoomCount());
        dashboard.setRecentReservations(reservationService.getRecentReservations());

        model.addAttribute("dashboard", dashboard);

        if (authentication != null) {
            userService.findByUsername(authentication.getName())
                    .ifPresent(user -> {
                        model.addAttribute("currentUser", user);
                    });
        }

        return "dashboard";
    }
}
