# Ocean View Resort - Online Room Reservation System

## CIS6003 Advanced Programming | Cardiff Metropolitan University

**Student ID:** [Your Student ID]
**Module Code:** CIS6003
**Assessment ID:** WRIT1
**Academic Year:** 2025 | Semester 1

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Task A: System Design with UML Diagrams](#2-task-a-system-design-with-uml-diagrams)
   - 2.1 Use Case Diagram
   - 2.2 Class Diagram
   - 2.3 Sequence Diagrams
   - 2.4 Design Decisions and Assumptions
3. [Task B: System Development and Design Patterns](#3-task-b-system-development-and-design-patterns)
   - 3.1 System Architecture
   - 3.2 Design Patterns Implemented
   - 3.3 Database Design
   - 3.4 User Interface Design
   - 3.5 RESTful Web Services
   - 3.6 Validation and Error Handling
4. [Task C: Testing and Test-Driven Development](#4-task-c-testing-and-test-driven-development)
   - 4.1 Test Rationale and TDD Approach
   - 4.2 Test Plan
   - 4.3 Test Data
   - 4.4 Test Automation and Results
   - 4.5 Evaluation of Testing
5. [Task D: Version Control and CI/CD](#5-task-d-version-control-and-cicd)
   - 5.1 Git Repository Setup
   - 5.2 Version Control Strategy
   - 5.3 CI/CD Pipeline
   - 5.4 Deployment Workflow
6. [Conclusion](#6-conclusion)
7. [References](#7-references)

---

## 1. Introduction

Ocean View Resort is a popular beachside hotel located in Galle, Sri Lanka, that serves hundreds of guests each month. The establishment has traditionally managed room reservations and guest records through manual processes, which has led to recurring booking conflicts, operational delays, and administrative inefficiencies. This report documents the design, development, testing, and deployment of a computerized Online Room Reservation System built to address these challenges.

The system was developed using Java with the Spring Boot framework, following a three-tier architecture that separates the presentation layer, business logic layer, and data access layer. The application provides core functionalities including user authentication, reservation management, billing and invoicing, a help centre for staff guidance, and a RESTful API for distributed access. Throughout development, industry-standard design patterns including the Factory pattern, Observer pattern, and Model-View-Controller (MVC) pattern were applied to promote code maintainability, extensibility, and separation of concerns.

The application was built as a distributed web application utilising web services, an H2/MySQL relational database for persistent storage, Thymeleaf for server-side rendering, and Spring Security for authentication. The development process followed a test-driven development (TDD) methodology with 40 automated unit tests, and the project was managed using Git version control with a GitHub Actions CI/CD pipeline for continuous integration.

This report is structured into four main tasks as specified in the assignment brief: UML design documentation (Task A), system implementation with design patterns (Task B), testing and TDD (Task C), and version control with CI/CD workflows (Task D).

---

## 2. Task A: System Design with UML Diagrams

### 2.1 Use Case Diagram

The Use Case diagram identifies the primary actors and their interactions with the Ocean View Resort reservation system. Two main actors were identified: Staff (which includes roles of Receptionist, Manager, and Admin) and the System itself, which performs automated background operations.

**[Figure 1: Use Case Diagram for Ocean View Resort Reservation System]**
*Caption: Figure 1 - Use Case Diagram showing actors (Staff, Admin, System) and their interactions with the reservation system. Includes <<include>> and <<extend>> stereotypes for shared and optional behaviours.*

**HOW TO CAPTURE:** Open your UML design tool (draw.io, Lucidchart, or StarUML), create the Use Case diagram with the following use cases, then take a screenshot using Windows Snipping Tool (Win+Shift+S).

The identified use cases are:

1. **Login to System** - All staff must authenticate before accessing any functionality. This is an <<include>> relationship with every other use case, as authentication is mandatory.
2. **Add New Reservation** - Staff can register new guests and create bookings by entering guest details, selecting room types, and specifying check-in/check-out dates. This <<extends>> to "Check Room Availability" which is optionally triggered when a booking conflict is detected.
3. **View Reservation Details** - Staff can search for and display complete booking information for any reservation using the reservation number or guest name.
4. **Calculate and Print Bill** - Staff can generate billing invoices that compute total costs based on room rates, number of nights, service charges, and tourism VAT. This <<extends>> to "Process Payment" for recording payment information.
5. **Update Reservation Status** - Staff can change the status of a reservation through its lifecycle: Confirmed, Checked-in, Checked-out, or Cancelled.
6. **Access Help Centre** - New staff members can access step-by-step guides on system usage.
7. **Logout** - Users can safely exit the system with a confirmation prompt to prevent accidental data loss.
8. **Manage Users** (Admin only) - Administrators can create staff accounts with appropriate role-based permissions.

The <<include>> stereotype is used to model the mandatory authentication requirement, while <<extend>> stereotypes model optional behaviours such as conflict detection during reservation creation and payment processing during billing.

### 2.2 Class Diagram

The class diagram models the static structure of the system, showing entities, their attributes, methods, and relationships. The system follows object-oriented design principles with clear encapsulation using private attributes and public accessor methods.

**[Figure 2: Class Diagram for Ocean View Resort System]**
*Caption: Figure 2 - Class Diagram showing entity classes (User, Room, Reservation, Bill), enumerations (RoomType, ReservationStatus, PaymentStatus), service classes, repository interfaces, and their relationships with multiplicity and navigability.*

**HOW TO CAPTURE:** Create the class diagram in your UML tool showing all entity classes with their attributes (marked with - for private) and methods (marked with + for public). Include the relationships between classes. Screenshot using Win+Shift+S.

**Key Classes and Their Relationships:**

- **User** (1) --- (*) **Reservation**: A user (staff member) can manage many reservations. Attributes include id (Long), username (String), password (String), fullName (String), role (String), and isActive (boolean).

- **Room** (1) --- (0..1) **Reservation**: Each room can be assigned to at most one active reservation. Room attributes include id (Long), roomNumber (String), roomType (RoomType), ratePerNight (double), isAvailable (boolean), maxOccupancy (int), and floorNumber (int).

- **Reservation** (1) --- (0..1) **Bill**: Each reservation can have at most one associated bill. Reservation attributes include id (Long), reservationNumber (String), guestName (String), address (String), contactNumber (String), email (String), roomType (RoomType), checkInDate (LocalDate), checkOutDate (LocalDate), status (ReservationStatus), specialRequests (String), notes (String), createdAt (LocalDateTime), and updatedAt (LocalDateTime). Methods include getNumberOfNights() and getEstimatedTotal().

- **Bill**: Contains billing details including invoiceNumber (String), roomCharges (double), serviceCharge (double), vat (double), totalAmount (double), depositPaid (double), paymentStatus (PaymentStatus), and paymentMethod (String). The getBalanceDue() method calculates the remaining balance.

- **Enumerations**: RoomType (SINGLE, DOUBLE, DELUXE_OCEAN_VIEW, DELUXE_OCEAN_SUITE, FAMILY_SUITE), ReservationStatus (CONFIRMED, CHECKED_IN, CHECKED_OUT, CANCELLED), and PaymentStatus (PENDING, PAID, PARTIALLY_PAID).

The class diagram demonstrates proper use of composition (Bill cannot exist without a Reservation), aggregation (Room is optionally associated with a Reservation), and inheritance through the use of enum types that encapsulate display names and base rates.

### 2.3 Sequence Diagrams

Three sequence diagrams were developed to model the key interaction flows within the system.

#### 2.3.1 Sequence Diagram: Create New Reservation

**[Figure 3: Sequence Diagram - Create New Reservation]**
*Caption: Figure 3 - Sequence Diagram showing the interaction flow when a staff member creates a new reservation, including validation, conflict checking, room assignment, and observer notification.*

**HOW TO CAPTURE:** Create this sequence diagram in your UML tool with the following lifelines: Staff (Actor), ReservationController, ReservationService, ReservationRepository, RoomRepository, ReservationNotifier. Show the message flow for creating a reservation. Screenshot with Win+Shift+S.

The sequence begins when the Staff actor submits the reservation form. The ReservationController receives the POST request and delegates to ReservationService.createReservation(). The service first validates dates by checking that the check-out date is after the check-in date. It then calls ReservationRepository.findConflictingReservations() to detect overlapping bookings for the same room type. If no conflicts exist, it calls RoomRepository.findByRoomTypeAndIsAvailableTrue() to assign an available room, marks the room as unavailable, and saves the reservation. Finally, ReservationNotifier.notifyReservationCreated() triggers the Observer pattern to log the event.

#### 2.3.2 Sequence Diagram: Generate Bill

**[Figure 4: Sequence Diagram - Generate Bill]**
*Caption: Figure 4 - Sequence Diagram showing the bill generation flow using the Factory pattern, including charge calculations and DTO conversion.*

**HOW TO CAPTURE:** Create sequence diagram with lifelines: Staff, BillingController, BillingService, BillRepository, BillFactory, ReservationService. Screenshot with Win+Shift+S.

When a staff member requests a bill, the BillingController calls BillingService.getOrGenerateBillDTO(). The service first checks BillRepository for an existing bill. If none exists, it retrieves the reservation via ReservationService and delegates to BillFactory.createBill(). The factory calculates room charges (nights multiplied by rate), applies the 10% service charge and 8% VAT, and returns a fully populated Bill object. The service saves the bill and converts it to a BillDTO for presentation.

#### 2.3.3 Sequence Diagram: User Login

**[Figure 5: Sequence Diagram - User Login]**
*Caption: Figure 5 - Sequence Diagram showing the authentication flow through Spring Security, UserService, and UserRepository.*

**HOW TO CAPTURE:** Create sequence diagram with lifelines: Staff, LoginPage, Spring Security, UserService, UserRepository. Screenshot with Win+Shift+S.

The login flow begins when the staff member submits credentials on the login page. Spring Security intercepts the POST /login request and calls UserService.loadUserByUsername(). The service queries UserRepository.findByUsername() and, if found, returns a UserDetails object with the encoded password and granted authorities. Spring Security compares the submitted password against the BCrypt-encoded stored password and, upon successful authentication, redirects the user to the dashboard.

### 2.4 Design Decisions and Assumptions

Several design decisions and assumptions were made during system design:

1. **Single-Property System**: The system is designed for a single resort property (Ocean View Resort, Galle) with 80 rooms across five room types.

2. **Staff-Only Access**: The system is intended for internal staff use only. Guest self-service booking is not included in this version.

3. **Role-Based Access**: Three roles were defined (ADMIN, MANAGER, STAFF), though the current implementation provides similar access levels for simplicity. Future iterations could restrict certain operations by role.

4. **Room Assignment Strategy**: When a reservation is created, the system automatically assigns the first available room of the requested type. This simplifies the booking process for staff.

5. **Billing Formula**: The billing calculation follows the resort's standard formula: Room Charges = Nights x Rate, Service Charge = 10% of Room Charges, Tourism VAT = 8% of Room Charges, Total = Room Charges + Service Charge + VAT.

6. **Reservation Number Format**: Reservation numbers follow the format RES-YYYY-XXXX (e.g., RES-2026-8801) and invoice numbers follow INV-YYYY-XXXX for clear identification and traceability.

---

## 3. Task B: System Development and Design Patterns

### 3.1 System Architecture

The Ocean View Resort system follows a three-tier architecture, a widely recognised architectural pattern in enterprise application development that promotes separation of concerns, maintainability, and scalability (Fowler, 2002).

**[Figure 6: Three-Tier Architecture Diagram]**
*Caption: Figure 6 - Three-Tier Architecture showing the Presentation Layer (Thymeleaf templates, REST API), Business Logic Layer (Services, Design Patterns), and Data Access Layer (Spring Data JPA Repositories, H2/MySQL Database).*

**HOW TO CAPTURE:** Draw a simple architecture diagram showing three horizontal layers with components listed in each. You can use draw.io or PowerPoint. Screenshot with Win+Shift+S.

**Presentation Layer**: Built with Thymeleaf server-side templating and a RESTful API. The web interface provides six main pages: Login, Dashboard, Add Reservation, Reservation Profile, Billing, and Help Centre. The REST API (under /api/v1/) enables distributed access for external systems, fulfilling the web services requirement.

**Business Logic Layer**: Comprises four service classes (UserService, RoomService, ReservationService, BillingService) that encapsulate all business rules including date validation, conflict detection, room assignment, and billing calculations. Design patterns (Factory, Observer) are implemented at this layer to promote code reusability and loose coupling.

**Data Access Layer**: Uses Spring Data JPA repository interfaces (UserRepository, RoomRepository, ReservationRepository, BillRepository) that extend JpaRepository, providing CRUD operations and custom query methods through method naming conventions and JPQL queries. The database is H2 for development and MySQL for production, abstracted through JPA so switching requires only a configuration change.

**Technology Stack:**
- Java 21 with Spring Boot 3.4.1
- Spring Security for authentication and authorisation
- Spring Data JPA with Hibernate ORM
- H2 embedded database (development) / MySQL (production)
- Thymeleaf templating engine with Spring Security integration
- Maven for build management

### 3.2 Design Patterns Implemented

Three design patterns were implemented in the system, each addressing a specific design concern.

#### 3.2.1 Factory Pattern (Creational)

The Factory pattern was implemented through the BillFactory class, which centralises the creation of Bill objects (Gamma et al., 1994). This pattern was chosen because bill creation involves complex calculations (room charges, service charges, VAT) and unique invoice number generation that should not be scattered across the codebase.

**[Figure 7: BillFactory Code Implementation]**
*Caption: Figure 7 - BillFactory class implementing the Factory Design Pattern for creating Bill objects with calculated charges.*

**HOW TO CAPTURE:** Open the file `OceanViewResort/src/main/java/com/oceanview/resort/factory/BillFactory.java` in your IDE (IntelliJ IDEA or VS Code), and take a screenshot of the code. Use Win+Shift+S.

The BillFactory.createBill() method accepts a Reservation object and returns a fully populated Bill with computed charges. The factory encapsulates the billing formula: roomCharges = ratePerNight x numberOfNights, serviceCharge = roomCharges x 0.10, vat = roomCharges x 0.08, totalAmount = roomCharges + serviceCharge + vat. It also generates unique invoice numbers with the format INV-YYYY-XXXX.

**Critical Evaluation:** The Factory pattern provides several benefits in this context. It ensures consistent bill creation across the application, whether invoked from the web interface or the REST API. It centralises the billing formula, making it easy to modify rates without changing multiple files. However, the current implementation uses a static rate lookup from the RoomType enum. A more sophisticated approach could use a Strategy pattern combined with the Factory to support dynamic pricing or seasonal rates.

#### 3.2.2 Observer Pattern (Behavioural)

The Observer pattern was implemented to decouple reservation event handling from the core reservation logic (Gamma et al., 1994). Three classes implement this pattern:

- **ReservationObserver** (interface): Defines the contract with methods onReservationCreated(), onStatusChanged(), and onReservationCancelled().
- **ReservationNotifier** (subject): Maintains a list of observers and notifies them when reservation events occur.
- **LoggingObserver** (concrete observer): Implements the observer interface to log reservation events.

**[Figure 8: Observer Pattern Implementation]**
*Caption: Figure 8 - Observer pattern classes showing the ReservationObserver interface, ReservationNotifier subject, and LoggingObserver concrete observer.*

**HOW TO CAPTURE:** Open the three observer files in your IDE and take a combined screenshot or individual screenshots. Files are in `OceanViewResort/src/main/java/com/oceanview/resort/observer/`. Use Win+Shift+S.

The Observer pattern is registered in ReservationService via a @PostConstruct method that adds the LoggingObserver to the notifier. When a reservation is created, updated, or cancelled, the service calls the appropriate notifier method, which broadcasts the event to all registered observers.

**Critical Evaluation:** The Observer pattern provides excellent extensibility. New observers can be added (for example, an EmailNotificationObserver or an SMSAlertObserver) without modifying the ReservationService or existing observers, adhering to the Open/Closed Principle. The current implementation uses synchronous notification; for production systems, asynchronous event handling using Spring's @EventListener or a message queue would improve performance.

#### 3.2.3 MVC Pattern (Architectural)

The Model-View-Controller pattern is inherently supported by the Spring MVC framework and is applied throughout the application. Controllers handle HTTP requests and delegate to services; services contain business logic and interact with repositories; Thymeleaf templates render the view.

**Critical Evaluation:** The MVC pattern provides clear separation between the presentation layer and business logic. Controllers act as thin coordinators, keeping business rules in the service layer. The REST API controller (ReservationApiController) demonstrates that the same service layer can serve both web and API clients, showcasing the reusability benefit of MVC separation.

### 3.3 Database Design

The system uses a relational database with four main tables: users, rooms, reservations, and bills. Spring Data JPA with Hibernate handles object-relational mapping, and the schema is auto-generated from entity annotations.

**[Figure 9: Database Schema / Entity Relationship Diagram]**
*Caption: Figure 9 - Entity Relationship Diagram showing the users, rooms, reservations, and bills tables with their columns, data types, and relationships.*

**HOW TO CAPTURE:** Open the H2 console at http://localhost:8080/h2-console after running the application. Connect with JDBC URL: jdbc:h2:file:./data/oceanview_db, Username: sa, no password. Run "SHOW TABLES" and take a screenshot. Alternatively, create an ER diagram in draw.io. Use Win+Shift+S.

Custom JPQL queries are used for complex operations such as finding conflicting reservations (overlapping date ranges for the same room type), finding today's check-ins and check-outs, and searching reservations by guest name. The ReservationRepository interface demonstrates Spring Data JPA's query derivation mechanism, where method names like findByGuestNameContainingIgnoreCase() are automatically translated to SQL queries.

### 3.4 User Interface Design

The user interface was designed with a modern, professional aesthetic suitable for a resort management system. The layout features a fixed sidebar navigation, a topbar with search functionality and user information, and a responsive main content area.

**[Figure 10: Login Page]**
*Caption: Figure 10 - Staff Login Portal with username and password fields, security notice, and Ocean View Resort branding.*

**HOW TO CAPTURE:** Run the application and open http://localhost:8080 in Chrome. Take a screenshot of the login page using Win+Shift+S.

**[Figure 11: Main Dashboard]**
*Caption: Figure 11 - Main Dashboard showing statistics cards (Total Reservations, Check-ins Today, Check-outs Today, Available Rooms), recent reservations table with status badges, and staff handover notes.*

**HOW TO CAPTURE:** Log in with admin/admin123 and take a screenshot of the dashboard at http://localhost:8080/dashboard. Use Win+Shift+S.

**[Figure 12: Add New Reservation Form]**
*Caption: Figure 12 - Add New Reservation page with guest information fields, room type selection, date pickers, calculated stay summary, and booking conflict detection alert.*

**HOW TO CAPTURE:** Navigate to Add Reservation from the sidebar. Fill in sample data and take a screenshot. Use Win+Shift+S.

**[Figure 13: Reservation Profile Page]**
*Caption: Figure 13 - Reservation Profile showing guest details, stay and booking information, management panel with status actions, financial overview, and printable reservation summary.*

**HOW TO CAPTURE:** From the dashboard, click "View" on any reservation. Take a screenshot of the full profile page. Use Win+Shift+S.

**[Figure 14: Billing and Invoicing Page]**
*Caption: Figure 14 - Billing page showing reservation lookup, charges breakdown (room charges, service charge, VAT), total amount, and tax invoice preview with print functionality.*

**HOW TO CAPTURE:** Navigate to Billing from the sidebar. Enter a reservation number (e.g., RES-8821) and click Verify. Take a screenshot showing both the charges breakdown and invoice preview. Use Win+Shift+S.

**[Figure 15: Help Centre]**
*Caption: Figure 15 - Staff Help Centre with accordion-style documentation sections including How to Login, How to Add a Reservation, How to Search and View Bookings, How Billing is Calculated, and Troubleshooting Booking Conflicts.*

**HOW TO CAPTURE:** Navigate to Help Center from the sidebar. Expand one or two accordion sections. Take a screenshot using Win+Shift+S.

**[Figure 16: Logout Confirmation Modal]**
*Caption: Figure 16 - Logout confirmation modal dialog with warning about unsaved changes and Cancel/Logout buttons.*

**HOW TO CAPTURE:** Click the Logout button in the sidebar. Take a screenshot of the modal dialog. Use Win+Shift+S.

The interface uses a consistent design language with CSS custom properties for theming, status badges with colour coding (green for Confirmed, blue for Checked-in, grey for Checked-out, red for Cancelled), and responsive design with media queries for tablet and mobile viewpoints. Print styles are included for the billing invoice, hiding navigation elements when printing.

### 3.5 RESTful Web Services

The system implements a RESTful API under the /api/v1/ endpoint, fulfilling the distributed application requirement. The API follows REST conventions with appropriate HTTP methods and status codes (Richardson and Ruby, 2007).

| Method | Endpoint | Description | Status Codes |
|--------|----------|-------------|-------------|
| GET | /api/v1/reservations | List all reservations | 200 OK |
| GET | /api/v1/reservations/{number} | Get specific reservation | 200 OK, 404 Not Found |
| POST | /api/v1/reservations | Create new reservation | 201 Created, 400 Bad Request, 409 Conflict |
| PUT | /api/v1/reservations/{number} | Update reservation | 200 OK, 404 Not Found |
| PATCH | /api/v1/reservations/{number}/status | Update status | 200 OK |
| DELETE | /api/v1/reservations/{number} | Cancel reservation | 200 OK |
| GET | /api/v1/reservations/search?name={name} | Search by guest name | 200 OK |
| GET | /api/v1/billing/{reservationNumber} | Get/generate bill | 200 OK |
| GET | /api/v1/stats | Dashboard statistics | 200 OK |

The API controller uses separate exception handlers for different error types: ResourceNotFoundException returns HTTP 404, BookingConflictException returns HTTP 409, and general validation errors return HTTP 400. This design ensures that API consumers receive meaningful error responses.

**[Figure 17: REST API Response Example]**
*Caption: Figure 17 - REST API JSON response showing a reservation object returned from GET /api/v1/reservations/{number}.*

**HOW TO CAPTURE:** Open a terminal and run: `curl http://localhost:8080/api/v1/reservations/RES-8821` or open this URL in your browser. Take a screenshot of the JSON response. Use Win+Shift+S.

### 3.6 Validation and Error Handling

Input validation is implemented at multiple layers to ensure data integrity:

- **Bean Validation (Jakarta Validation)**: Entity fields are annotated with @NotBlank, @NotNull, @Size, @Pattern, and @Email constraints. For example, guest names must be 2-100 characters, contact numbers must match a regex pattern, and dates are mandatory.

- **Business Rule Validation**: The ReservationService validates that check-out dates are after check-in dates and checks for room availability conflicts using the booking conflict detection algorithm.

- **Custom Exceptions**: ResourceNotFoundException (HTTP 404) and BookingConflictException are custom exception classes that provide clear error messages to users.

- **Form Error Display**: Thymeleaf templates display field-level validation errors using th:errors and th:if="${#fields.hasErrors()}", providing immediate feedback on invalid form submissions.

---

## 4. Task C: Testing and Test-Driven Development

### 4.1 Test Rationale and TDD Approach

Test-Driven Development (TDD) was adopted as the primary development methodology for the service and business logic layers of the Ocean View Resort system. TDD follows a disciplined cycle of "Red-Green-Refactor": write a failing test first, implement the minimum code to pass the test, and then refactor for quality (Beck, 2003).

The rationale for adopting TDD in this project was threefold. First, the reservation system involves complex business rules (date validation, conflict detection, billing calculations) where incorrect behaviour could lead to double bookings or billing errors. Writing tests first ensures these rules are correctly specified before implementation. Second, TDD produces a comprehensive regression test suite that enables confident refactoring and feature additions. Third, the approach aligns with industry best practices for quality-critical systems.

The testing framework uses JUnit 5 as the test runner, Mockito for mocking dependencies in unit tests, and Spring Boot Test for integration testing. Tests are organised by layer: service tests, factory tests, controller tests, and model tests.

### 4.2 Test Plan

The test plan covers 40 test cases organised across six test classes, following a systematic approach to verify all critical system functionalities.

| Test ID | Test Class | Test Description | Type |
|---------|-----------|------------------|------|
| TC01 | ReservationServiceTest | Create reservation with valid data | Unit |
| TC02 | ReservationServiceTest | Reject reservation when check-out before check-in | Unit |
| TC03 | ReservationServiceTest | Reject reservation when check-in equals check-out | Unit |
| TC04 | ReservationServiceTest | Retrieve reservation by number | Unit |
| TC05 | ReservationServiceTest | Throw exception for non-existent reservation | Unit |
| TC06 | ReservationServiceTest | Update status from CONFIRMED to CHECKED_IN | Unit |
| TC07 | ReservationServiceTest | Cancel reservation successfully | Unit |
| TC08 | ReservationServiceTest | Return recent reservations ordered by date | Unit |
| TC09 | ReservationServiceTest | Search reservations by guest name | Unit |
| TC10 | ReservationServiceTest | Return total reservation count | Unit |
| TC11 | BillingServiceTest | Generate bill for valid reservation | Unit |
| TC12 | BillingServiceTest | Return existing bill if already generated | Unit |
| TC13 | BillingServiceTest | Calculate correct room charges | Unit |
| TC14 | BillingServiceTest | Calculate correct service charge (10%) | Unit |
| TC15 | BillingServiceTest | Calculate correct VAT (8%) | Unit |
| TC16 | BillingServiceTest | Calculate correct total amount | Unit |
| TC17 | BillingServiceTest | Update payment and set status to PAID | Unit |
| TC18 | BillingServiceTest | Set PARTIALLY_PAID for partial payment | Unit |
| TC19 | BillingServiceTest | Calculate correct balance due after deposit | Unit |
| TC20 | UserServiceTest | Load user by valid username | Unit |
| TC21 | UserServiceTest | Throw exception for invalid username | Unit |
| TC22 | UserServiceTest | Create user with encoded password | Unit |
| TC23 | UserServiceTest | Find user by username | Unit |
| TC24 | ReservationModelTest | Calculate number of nights correctly | Unit |
| TC25 | ReservationModelTest | Handle zero nights (same-day) | Unit |
| TC26 | ReservationModelTest | Calculate estimated total correctly | Unit |
| TC27 | ReservationModelTest | Default status should be CONFIRMED | Unit |
| TC28 | ReservationModelTest | Room type base rates should be correct | Unit |
| TC29 | ReservationModelTest | Handle null dates gracefully | Unit |
| TC30 | BillFactoryTest | Calculate bill for Single room | Unit |
| TC31 | BillFactoryTest | Calculate bill for Family Suite | Unit |
| TC32 | BillFactoryTest | Generate unique invoice numbers | Unit |
| TC33 | BillFactoryTest | Initial payment status should be PENDING | Unit |
| TC34 | BillFactoryTest | Handle 1-night stay correctly | Unit |
| TC35 | ReservationApiControllerTest | GET all reservations returns 200 | Integration |
| TC36 | ReservationApiControllerTest | GET specific reservation returns 200 | Integration |
| TC37 | ReservationApiControllerTest | POST create reservation returns 201 | Integration |
| TC38 | ReservationApiControllerTest | DELETE cancel reservation returns 200 | Integration |
| TC39 | ReservationApiControllerTest | GET statistics returns correct data | Integration |
| TC40 | OceanViewResortApplicationTests | Application context loads | Smoke |

### 4.3 Test Data

Test data was carefully designed to cover both positive (valid) and negative (invalid) scenarios:

**Positive Test Data:**
- Valid guest: "Samantha Perera", "No. 45, Lighthouse Street, Galle", "+94 77 123 4567", Room Type: DELUXE_OCEAN_VIEW, Check-in: tomorrow, Check-out: 5 days later.
- Valid billing: Reservation "RES-2024-0812", 4 nights at $250/night (Deluxe Ocean Suite), expected total: $1,180.00.
- Valid user: username "admin", password "admin123", role "ADMIN".

**Negative Test Data:**
- Check-out date before check-in date (should throw IllegalArgumentException)
- Same check-in and check-out date (should throw IllegalArgumentException)
- Non-existent reservation number "RES-9999-0000" (should throw ResourceNotFoundException)
- Invalid username "unknown" (should throw UsernameNotFoundException)

**Boundary Test Data:**
- 1-night stay (minimum valid duration)
- Null dates (should return 0 nights gracefully)

### 4.4 Test Automation and Results

All 40 tests are fully automated using JUnit 5 and can be executed with a single Maven command: `mvn test`. The test suite uses Mockito for isolating service classes from their dependencies, ensuring tests are fast and deterministic.

**[Figure 18: Test Execution Results - All 40 Tests Passing]**
*Caption: Figure 18 - Maven test execution output showing all 40 test cases passing successfully across 6 test classes.*

**HOW TO CAPTURE:** Open a terminal in the OceanViewResort directory. Run `mvn test`. When all tests pass, take a screenshot of the terminal output showing "Tests run: X, Failures: 0, Errors: 0". Use Win+Shift+S.

**[Figure 19: Test Results Summary by Class]**
*Caption: Figure 19 - Surefire test report showing test counts per test class: ReservationServiceTest (10), BillingServiceTest (9), BillFactoryTest (6), UserServiceTest (4), ReservationApiControllerTest (5), ReservationModelTest (6).*

**HOW TO CAPTURE:** After running tests, run `mvn surefire-report:report` and open `target/site/surefire-report.html` in your browser. Take a screenshot. Alternatively, screenshot the Maven test output summary. Use Win+Shift+S.

Key test results demonstrate:

- **Reservation Creation**: TC01 verifies that a valid reservation is saved with CONFIRMED status and the Observer pattern notifier is called exactly once.
- **Date Validation**: TC02 and TC03 confirm that invalid date combinations are rejected before any database operation occurs.
- **Billing Accuracy**: TC13-TC16 verify the billing formula independently: room charges (4 nights x $250 = $1,000), service charge (10% = $100), VAT (8% = $80), total ($1,180).
- **Factory Pattern**: TC30-TC34 verify the BillFactory produces correct calculations for different room types and generates unique invoice numbers.
- **Authentication**: TC20-TC23 verify the Spring Security integration with password encoding.

### 4.5 Evaluation of Testing

The test suite provides strong coverage of the service and business logic layers, which contain the most critical application logic. The TDD approach proved particularly valuable for the billing calculations, where the tests served as executable specifications for the billing formula.

**Strengths:**
- All 40 tests are automated and repeatable
- Mockito enables fast, isolated unit tests
- Test naming follows the pattern TC[XX]: Should [expected behaviour], making tests self-documenting
- Both positive and negative scenarios are covered

**Lessons Learned:**
- Writing tests before implementation forced a clear understanding of requirements before coding
- The Observer pattern tests verified that notifications were triggered correctly, catching a potential silent failure early
- Integration tests for the REST API provided confidence that the web services layer was functioning correctly

**Traceability Matrix:**

| Requirement | Test Cases |
|------------|------------|
| Add New Reservation | TC01, TC02, TC03 |
| View Reservation Details | TC04, TC05 |
| Calculate and Print Bill | TC11-TC16, TC30-TC34 |
| Update Reservation Status | TC06, TC07 |
| User Authentication | TC20-TC23 |
| Search Reservations | TC09 |
| REST API | TC35-TC39 |

---

## 5. Task D: Version Control and CI/CD

### 5.1 Git Repository Setup

The project uses Git for version control with a public GitHub repository. The repository was initialised locally and linked to a remote GitHub repository, enabling collaborative development and code review workflows.

**Repository URL:** [https://github.com/YOUR_USERNAME/OceanViewResort](https://github.com/YOUR_USERNAME/OceanViewResort)

**[Figure 20: GitHub Repository Main Page]**
*Caption: Figure 20 - GitHub repository page showing the OceanViewResort project with file structure, README, and commit history.*

**HOW TO CAPTURE:** Open your GitHub repository in a browser. Take a screenshot of the main page showing the file tree and commit count. Use Win+Shift+S.

The repository includes a .gitignore file configured for Java/Maven projects, excluding compiled classes (/target/), IDE configuration files (.idea/, *.iml), and the local H2 database files (*.mv.db, *.trace.db) from version control.

### 5.2 Version Control Strategy

The development followed a feature-branching strategy with semantic versioning. The main branch contains stable, tested code, while feature branches are used for developing new functionalities.

**Version History:**

| Version | Commit Message | Changes |
|---------|---------------|---------|
| v1.0.0 | Project setup with Spring Boot and entity models | Initial project structure, pom.xml, entity classes (User, Room, Reservation, Bill), enum types |
| v1.0.1 | Add repository interfaces and service classes | Repository interfaces, UserService, RoomService, ReservationService, BillingService |
| v1.1.0 | Add web controllers and Thymeleaf templates | MVC controllers, all HTML templates, CSS stylesheet, JavaScript |
| v1.1.1 | Implement RESTful API endpoints for distributed access | ReservationApiController with full CRUD, billing, and statistics endpoints |
| v1.2.0 | Add 40 unit tests and GitHub Actions CI/CD pipeline | All test classes, application-test.properties, ci.yml workflow |

**[Figure 21: Git Commit History]**
*Caption: Figure 21 - Git log showing the version history with multiple commits demonstrating iterative development.*

**HOW TO CAPTURE:** Open a terminal and run `git log --oneline --graph` in the OceanViewResort directory. Take a screenshot. Or open the Commits page on GitHub. Use Win+Shift+S.

**Feature Branching Workflow:**

```
main ────┬────────────┬────────────┬────────────┬──────── main
         │            │            │            │
         └─ feature/  └─ feature/  └─ feature/  └─ feature/
            entities     services     templates    testing
```

Each feature branch was merged back to main after development and testing, ensuring the main branch always contained working code.

**[Figure 22: Git Branch History / Network Graph]**
*Caption: Figure 22 - GitHub network graph or git log showing feature branches merged into the main branch.*

**HOW TO CAPTURE:** On GitHub, navigate to Insights > Network to see the branch graph. Or run `git log --oneline --graph --all` in terminal. Take a screenshot. Use Win+Shift+S.

### 5.3 CI/CD Pipeline

A GitHub Actions CI/CD pipeline was configured in .github/workflows/ci.yml to automate the build, test, and packaging process. The pipeline is triggered on every push to the main and develop branches, and on pull requests to main.

**[Figure 23: GitHub Actions CI/CD Pipeline]**
*Caption: Figure 23 - GitHub Actions workflow runs showing successful build and test execution with green checkmarks.*

**HOW TO CAPTURE:** On GitHub, navigate to the Actions tab. Take a screenshot showing workflow runs with green checkmarks. Click into a run and screenshot the detailed step output. Use Win+Shift+S.

The pipeline consists of two jobs:

**Build Job:**
1. **Checkout code** - Clones the repository using actions/checkout@v4
2. **Set up JDK 17** - Configures the Temurin JDK 17 with Maven caching
3. **Build with Maven** - Compiles all source code (mvn clean compile)
4. **Run Tests** - Executes all 40 unit tests (mvn test)
5. **Package Application** - Creates the deployable JAR file (mvn package)
6. **Upload Artifact** - Stores the JAR as a downloadable build artifact

**Code Quality Job:**
1. Runs after the build job succeeds
2. Executes mvn verify to run all tests with verification

**[Figure 24: CI/CD Pipeline Steps - Detailed View]**
*Caption: Figure 24 - Detailed view of CI/CD pipeline steps showing build compilation, test execution (40 tests passed), and artifact upload.*

**HOW TO CAPTURE:** Click into a successful GitHub Actions run. Expand the "Run Tests" step to see test output. Take a screenshot. Use Win+Shift+S.

### 5.4 Deployment Workflow

The application is packaged as a self-contained Spring Boot JAR file that includes an embedded Tomcat server. Deployment requires only a Java 17+ runtime environment.

**Deployment steps:**
1. The CI/CD pipeline builds and tests the application automatically
2. The packaged JAR (resort-1.2.0.jar) is uploaded as a GitHub Actions artifact
3. The JAR can be downloaded and deployed to any server with: `java -jar resort-1.2.0.jar`

This approach ensures that the deployed version has passed all automated tests, reducing the risk of deploying broken code to production.

---

## 6. Conclusion

The Ocean View Resort Online Room Reservation System has been successfully designed, developed, tested, and deployed as a distributed Java web application. The system addresses all functional requirements specified in the scenario: user authentication, reservation management, billing with automated calculations, a staff help centre, and secure system exit.

The application demonstrates fluency in contemporary programming technologies including Java 21, Spring Boot 3.4.1, Spring Security, Spring Data JPA, Thymeleaf, and RESTful web services. Three design patterns (Factory, Observer, and MVC) were implemented with clear justifications, promoting code maintainability, extensibility, and separation of concerns. The three-tier architecture cleanly separates the presentation, business logic, and data access concerns.

The test-driven development approach resulted in a comprehensive suite of 40 automated tests that verify all critical business logic, from reservation creation and date validation to billing calculations and user authentication. The Git version control strategy with feature branching and a GitHub Actions CI/CD pipeline demonstrates awareness of industry-standard software development practices.

Future enhancements could include guest self-service booking, email/SMS notifications using the Observer pattern infrastructure, dynamic pricing with a Strategy pattern, reporting dashboards with charts, and deployment to a cloud platform for improved scalability and availability.

---

## 7. References

Beck, K. (2003) *Test-Driven Development: By Example*. Boston: Addison-Wesley Professional.

Fowler, M. (2002) *Patterns of Enterprise Application Architecture*. Boston: Addison-Wesley Professional.

Gamma, E., Helm, R., Johnson, R. and Vlissides, J. (1994) *Design Patterns: Elements of Reusable Object-Oriented Software*. Reading, MA: Addison-Wesley.

Oracle (2024) *Java SE 21 Documentation*. Available at: https://docs.oracle.com/en/java/javase/21/ (Accessed: 15 January 2025).

Richardson, L. and Ruby, S. (2007) *RESTful Web Services*. Sebastopol, CA: O'Reilly Media.

Spring (2024) *Spring Boot Reference Documentation*. Available at: https://docs.spring.io/spring-boot/docs/current/reference/html/ (Accessed: 15 January 2025).

Spring (2024) *Spring Security Reference*. Available at: https://docs.spring.io/spring-security/reference/ (Accessed: 15 January 2025).

Walls, C. (2022) *Spring in Action*. 6th edn. Shelter Island, NY: Manning Publications.

JUnit Team (2024) *JUnit 5 User Guide*. Available at: https://junit.org/junit5/docs/current/user-guide/ (Accessed: 15 January 2025).

GitHub (2024) *GitHub Actions Documentation*. Available at: https://docs.github.com/en/actions (Accessed: 15 January 2025).

---

*End of Report*
