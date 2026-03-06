package com.oceanview.resort.controller;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import com.oceanview.resort.controller.api.ReservationApiController;
import com.oceanview.resort.dto.ReservationDTO;
import com.oceanview.resort.model.Reservation;
import com.oceanview.resort.model.enums.ReservationStatus;
import com.oceanview.resort.model.enums.RoomType;
import com.oceanview.resort.config.SecurityConfig;
import com.oceanview.resort.service.BillingService;
import com.oceanview.resort.service.ReservationService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
import org.springframework.context.annotation.Import;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.http.MediaType;
import org.springframework.security.test.context.support.WithMockUser;
import org.springframework.test.web.servlet.MockMvc;

import java.time.LocalDate;
import java.util.List;

import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;

/**
 * Integration tests for the REST API controller.
 * Tests the web service endpoints used for distributed application communication.
 */
@WebMvcTest(ReservationApiController.class)
@Import(SecurityConfig.class)
class ReservationApiControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockitoBean
    private ReservationService reservationService;

    @MockitoBean
    private BillingService billingService;

    private ObjectMapper objectMapper;
    private Reservation sampleReservation;

    @BeforeEach
    void setUp() {
        objectMapper = new ObjectMapper();
        objectMapper.registerModule(new JavaTimeModule());

        sampleReservation = new Reservation();
        sampleReservation.setId(1L);
        sampleReservation.setReservationNumber("RES-2024-8801");
        sampleReservation.setGuestName("Test Guest");
        sampleReservation.setAddress("Test Address");
        sampleReservation.setContactNumber("+94 77 000 0000");
        sampleReservation.setRoomType(RoomType.DOUBLE);
        sampleReservation.setCheckInDate(LocalDate.now().plusDays(1));
        sampleReservation.setCheckOutDate(LocalDate.now().plusDays(3));
        sampleReservation.setStatus(ReservationStatus.CONFIRMED);
    }

    @Test
    @WithMockUser
    @DisplayName("TC24: GET /api/v1/reservations should return all reservations")
    void testGetAllReservations_ShouldReturnList() throws Exception {
        when(reservationService.getAllReservations()).thenReturn(List.of(sampleReservation));

        mockMvc.perform(get("/api/v1/reservations"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].guestName").value("Test Guest"));
    }

    @Test
    @WithMockUser
    @DisplayName("TC25: GET /api/v1/reservations/{number} should return specific reservation")
    void testGetReservation_ShouldReturnSingle() throws Exception {
        when(reservationService.getByReservationNumber("RES-2024-8801"))
                .thenReturn(sampleReservation);

        mockMvc.perform(get("/api/v1/reservations/RES-2024-8801"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.reservationNumber").value("RES-2024-8801"))
                .andExpect(jsonPath("$.guestName").value("Test Guest"));
    }

    @Test
    @WithMockUser
    @DisplayName("TC26: POST /api/v1/reservations should create new reservation")
    void testCreateReservation_ShouldReturnCreated() throws Exception {
        when(reservationService.createReservation(any(ReservationDTO.class)))
                .thenReturn(sampleReservation);

        ReservationDTO dto = new ReservationDTO();
        dto.setGuestName("Test Guest");
        dto.setAddress("Test Address");
        dto.setContactNumber("+94 77 000 0000");
        dto.setRoomType(RoomType.DOUBLE);
        dto.setCheckInDate(LocalDate.now().plusDays(1));
        dto.setCheckOutDate(LocalDate.now().plusDays(3));

        mockMvc.perform(post("/api/v1/reservations")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(dto)))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.guestName").value("Test Guest"));
    }

    @Test
    @WithMockUser
    @DisplayName("TC27: GET /api/v1/stats should return dashboard statistics")
    void testGetStatistics_ShouldReturnStats() throws Exception {
        when(reservationService.getTotalReservationCount()).thenReturn(100L);
        when(reservationService.getCheckInsTodayCount()).thenReturn(5L);
        when(reservationService.getCheckOutsTodayCount()).thenReturn(3L);

        mockMvc.perform(get("/api/v1/stats"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.totalReservations").value(100))
                .andExpect(jsonPath("$.checkInsToday").value(5))
                .andExpect(jsonPath("$.checkOutsToday").value(3));
    }

    @Test
    @WithMockUser
    @DisplayName("TC28: DELETE /api/v1/reservations/{number} should cancel reservation")
    void testDeleteReservation_ShouldReturnSuccess() throws Exception {
        when(reservationService.cancelReservation("RES-2024-8801"))
                .thenReturn(sampleReservation);

        mockMvc.perform(delete("/api/v1/reservations/RES-2024-8801"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.message").exists());
    }
}
