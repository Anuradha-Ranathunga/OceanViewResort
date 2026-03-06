package com.oceanview.resort.controller;

import com.oceanview.resort.dto.BillDTO;
import com.oceanview.resort.service.BillingService;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

/**
 * Controller for billing and invoicing pages.
 * Handles bill generation, viewing, and payment updates.
 */
@Controller
@RequestMapping("/billing")
public class BillingController {

    private final BillingService billingService;

    public BillingController(BillingService billingService) {
        this.billingService = billingService;
    }

    @GetMapping
    public String billingPage(Model model) {
        return "billing";
    }

    @GetMapping("/lookup")
    public String lookupBill(@RequestParam String reservationNumber, Model model) {
        try {
            BillDTO bill = billingService.getOrGenerateBillDTO(reservationNumber);
            model.addAttribute("bill", bill);
        } catch (Exception e) {
            model.addAttribute("error", "Reservation not found: " + reservationNumber);
        }
        return "billing";
    }

    @GetMapping("/generate/{reservationNumber}")
    public String generateBill(@PathVariable String reservationNumber,
                               RedirectAttributes redirectAttributes) {
        try {
            billingService.generateBill(reservationNumber);
            redirectAttributes.addFlashAttribute("success", "Bill generated successfully!");
        } catch (Exception e) {
            redirectAttributes.addFlashAttribute("error", e.getMessage());
        }
        return "redirect:/billing/lookup?reservationNumber=" + reservationNumber;
    }

    @PostMapping("/payment")
    public String updatePayment(@RequestParam String invoiceNumber,
                                @RequestParam double depositPaid,
                                @RequestParam String paymentMethod,
                                RedirectAttributes redirectAttributes) {
        try {
            billingService.updatePayment(invoiceNumber, depositPaid, paymentMethod);
            redirectAttributes.addFlashAttribute("success", "Payment updated successfully!");
        } catch (Exception e) {
            redirectAttributes.addFlashAttribute("error", e.getMessage());
        }
        return "redirect:/billing";
    }
}
