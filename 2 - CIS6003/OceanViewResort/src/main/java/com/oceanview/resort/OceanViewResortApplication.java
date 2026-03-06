package com.oceanview.resort;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

/**
 * Main application class for Ocean View Resort Reservation System.
 * Uses Spring Boot auto-configuration with embedded Tomcat server.
 */
@SpringBootApplication
public class OceanViewResortApplication {

    public static void main(String[] args) {
        SpringApplication.run(OceanViewResortApplication.class, args);
    }
}
