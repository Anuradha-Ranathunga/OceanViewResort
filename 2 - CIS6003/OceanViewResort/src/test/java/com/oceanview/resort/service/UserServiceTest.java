package com.oceanview.resort.service;

import com.oceanview.resort.model.User;
import com.oceanview.resort.repository.UserRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.when;

/**
 * Unit tests for UserService authentication logic.
 */
@ExtendWith(MockitoExtension.class)
class UserServiceTest {

    @Mock
    private UserRepository userRepository;

    @Mock
    private PasswordEncoder passwordEncoder;

    @InjectMocks
    private UserService userService;

    private User testUser;

    @BeforeEach
    void setUp() {
        testUser = new User("admin", "$2a$10$encodedPassword", "Admin Staff", "ADMIN");
        testUser.setId(1L);
        testUser.setActive(true);
    }

    @Test
    @DisplayName("TC20: Should load user by valid username")
    void testLoadUserByUsername_ValidUser_ShouldReturn() {
        when(userRepository.findByUsername("admin")).thenReturn(Optional.of(testUser));

        UserDetails userDetails = userService.loadUserByUsername("admin");

        assertNotNull(userDetails);
        assertEquals("admin", userDetails.getUsername());
        assertTrue(userDetails.isEnabled());
    }

    @Test
    @DisplayName("TC21: Should throw exception for invalid username")
    void testLoadUserByUsername_InvalidUser_ShouldThrow() {
        when(userRepository.findByUsername("unknown")).thenReturn(Optional.empty());

        assertThrows(UsernameNotFoundException.class,
                () -> userService.loadUserByUsername("unknown"));
    }

    @Test
    @DisplayName("TC22: Should create new user with encoded password")
    void testCreateUser_ShouldEncodePassword() {
        when(passwordEncoder.encode("rawPass")).thenReturn("$2a$10$encoded");
        when(userRepository.save(any(User.class))).thenReturn(testUser);

        User result = userService.createUser("newuser", "rawPass", "New User", "STAFF");

        assertNotNull(result);
    }

    @Test
    @DisplayName("TC23: Should find user by username")
    void testFindByUsername_ShouldReturnOptional() {
        when(userRepository.findByUsername("admin")).thenReturn(Optional.of(testUser));

        Optional<User> result = userService.findByUsername("admin");

        assertTrue(result.isPresent());
        assertEquals("Admin Staff", result.get().getFullName());
    }
}
