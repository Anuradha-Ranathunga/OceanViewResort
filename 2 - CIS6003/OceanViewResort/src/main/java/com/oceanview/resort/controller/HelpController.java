package com.oceanview.resort.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

/**
 * Controller for the Help Center / Staff documentation page.
 * Provides guidelines on how to use the reservation system.
 */
@Controller
public class HelpController {

    @GetMapping("/help")
    public String helpCenter() {
        return "help";
    }
}
