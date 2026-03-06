# Ocean View Resort - Online Room Reservation System

## CIS6003 Advanced Programming | Cardiff Metropolitan University

A distributed Java web application for managing hotel room reservations at Ocean View Resort, Galle, Sri Lanka. Built with Spring Boot, Thymeleaf, Spring Security, JPA, and RESTful Web Services.

---

## Table of Contents

1. [Prerequisites](#1-prerequisites)
2. [Project Setup](#2-project-setup)
3. [Running the Application](#3-running-the-application)
4. [Accessing the System](#4-accessing-the-system)
5. [Running Tests](#5-running-tests)
6. [Project Structure](#6-project-structure)
7. [REST API Endpoints](#7-rest-api-endpoints)
8. [Database Configuration](#8-database-configuration)
9. [Git & GitHub Setup](#9-git--github-setup)
10. [Troubleshooting](#10-troubleshooting)

---

## 1. Prerequisites

Before running this project, ensure you have the following installed on your machine:

| Software | Minimum Version | Download Link |
|----------|----------------|---------------|
| **Java JDK** | 17 or higher | https://adoptium.net/temurin/releases/ |
| **Apache Maven** | 3.8 or higher | https://maven.apache.org/download.cgi |
| **Git** | 2.30 or higher | https://git-scm.com/downloads |
| **Web Browser** | Chrome / Firefox / Edge (latest) | - |

### Verify Installation

Open a terminal (Command Prompt / PowerShell / Git Bash) and run:

```bash
java -version
```
Expected output: `openjdk version "17.x.x"` or higher

```bash
mvn -version
```
Expected output: `Apache Maven 3.x.x`

```bash
git --version
```
Expected output: `git version 2.x.x`

> **Note:** If any command is not recognized, ensure the tool's `bin` directory is added to your system `PATH` environment variable.

---

## 2. Project Setup

### Step 1: Navigate to the Project Directory

```bash
cd "D:\Assignment\CA Researchers\45\2 - CIS6003\OceanViewResort"
```

### Step 2: Install Dependencies

Maven will automatically download all required dependencies (Spring Boot, Thymeleaf, H2 Database, etc.):

```bash
mvn clean install -DskipTests
```

This may take 2-5 minutes on the first run as Maven downloads all libraries.

### Step 3: Verify the Build

```bash
mvn compile
```

If successful, you will see: `BUILD SUCCESS`

---

## 3. Running the Application

### Option A: Using Maven (Recommended)

```bash
mvn spring-boot:run
```

### Option B: Using the JAR File

First, package the application:

```bash
mvn clean package -DskipTests
```

Then run the generated JAR:

```bash
java -jar target/resort-1.2.0.jar
```

### Successful Startup

When the application starts successfully, you will see output similar to:

```
  .   ____          _            __ _ _
 /\\ / ___'_ __ _ _(_)_ __  __ _ \ \ \ \
( ( )\___ | '_ | '_| | '_ \/ _` | \ \ \ \
 \\/  ___)| |_)| | | | | || (_| |  ) ) ) )
  '  |____| .__|_| |_|_| |_\__, | / / / /
 =========|_|==============|___/=/_/_/_/
 :: Spring Boot ::                (v3.2.4)

Started OceanViewResortApplication in X.XXX seconds
```

The application will be running on **port 8080**.

---

## 4. Accessing the System

### Login Page

Open your web browser and navigate to:

```
http://localhost:8080
```

This will redirect you to the **Staff Login Portal**.

### Default User Credentials

| Username | Password | Role | Access Level |
|----------|----------|------|-------------|
| `admin` | `admin123` | ADMIN | Full system access |
| `dilshan` | `staff123` | STAFF | Standard staff access |
| `amantha` | `staff123` | STAFF | Standard staff access |
| `chaminda` | `staff123` | MANAGER | Manager-level access |

### System Pages

After logging in, you can access the following pages:

| Page | URL | Description |
|------|-----|-------------|
| **Dashboard** | `/dashboard` | Overview with stats, recent reservations, notes |
| **Add Reservation** | `/reservations/add` | Create a new guest booking |
| **Reservation Profile** | `/reservations/profile/{RES-NUMBER}` | View full booking details |
| **Billing** | `/billing` | Generate invoices and view charges |
| **Help Center** | `/help` | Staff documentation and guides |

### H2 Database Console (Development)

To inspect the database directly:

```
http://localhost:8080/h2-console
```

Connection settings:
- **JDBC URL:** `jdbc:h2:file:./data/oceanview_db`
- **Username:** `sa`
- **Password:** *(leave empty)*

---

## 5. Running Tests

### Run All Tests

```bash
mvn test
```

### Run a Specific Test Class

```bash
mvn test -Dtest=ReservationServiceTest
```

```bash
mvn test -Dtest=BillingServiceTest
```

```bash
mvn test -Dtest=BillFactoryTest
```

```bash
mvn test -Dtest=UserServiceTest
```

```bash
mvn test -Dtest=ReservationApiControllerTest
```

```bash
mvn test -Dtest=ReservationModelTest
```

### Test Summary

| Test Class | Tests | What It Covers |
|-----------|-------|---------------|
| `ReservationServiceTest` | 10 | CRUD operations, validation, status updates |
| `BillingServiceTest` | 9 | Bill generation, charge calculations, payments |
| `BillFactoryTest` | 6 | Factory pattern, room rate calculations |
| `UserServiceTest` | 4 | Authentication, user creation |
| `ReservationApiControllerTest` | 5 | REST API endpoints |
| `ReservationModelTest` | 6 | Entity calculations, defaults |
| **Total** | **40** | |

### Generate Test Report

```bash
mvn surefire-report:report
```

The HTML report will be available at: `target/site/surefire-report.html`

---

## 6. Project Structure

```
OceanViewResort/
├── pom.xml                          # Maven build configuration
├── .gitignore                       # Git ignore rules
├── README.md                        # This file
├── .github/
│   └── workflows/
│       └── ci.yml                   # GitHub Actions CI/CD pipeline
│
├── src/
│   ├── main/
│   │   ├── java/com/oceanview/resort/
│   │   │   ├── OceanViewResortApplication.java   # Main entry point
│   │   │   │
│   │   │   ├── config/
│   │   │   │   ├── SecurityConfig.java           # Spring Security setup
│   │   │   │   └── DataInitializer.java          # Seed data loader
│   │   │   │
│   │   │   ├── model/                            # JPA Entities
│   │   │   │   ├── User.java
│   │   │   │   ├── Room.java
│   │   │   │   ├── Reservation.java
│   │   │   │   ├── Bill.java
│   │   │   │   └── enums/
│   │   │   │       ├── RoomType.java
│   │   │   │       ├── ReservationStatus.java
│   │   │   │       └── PaymentStatus.java
│   │   │   │
│   │   │   ├── repository/                       # Data Access Layer
│   │   │   │   ├── UserRepository.java
│   │   │   │   ├── RoomRepository.java
│   │   │   │   ├── ReservationRepository.java
│   │   │   │   └── BillRepository.java
│   │   │   │
│   │   │   ├── service/                          # Business Logic Layer
│   │   │   │   ├── UserService.java
│   │   │   │   ├── RoomService.java
│   │   │   │   ├── ReservationService.java
│   │   │   │   └── BillingService.java
│   │   │   │
│   │   │   ├── dto/                              # Data Transfer Objects
│   │   │   │   ├── ReservationDTO.java
│   │   │   │   ├── BillDTO.java
│   │   │   │   └── DashboardDTO.java
│   │   │   │
│   │   │   ├── controller/                       # Web Controllers (MVC)
│   │   │   │   ├── AuthController.java
│   │   │   │   ├── DashboardController.java
│   │   │   │   ├── ReservationController.java
│   │   │   │   ├── BillingController.java
│   │   │   │   ├── HelpController.java
│   │   │   │   └── api/
│   │   │   │       └── ReservationApiController.java  # REST API
│   │   │   │
│   │   │   ├── factory/                          # Factory Pattern
│   │   │   │   └── BillFactory.java
│   │   │   │
│   │   │   ├── observer/                         # Observer Pattern
│   │   │   │   ├── ReservationObserver.java
│   │   │   │   ├── ReservationNotifier.java
│   │   │   │   └── LoggingObserver.java
│   │   │   │
│   │   │   └── exception/                        # Custom Exceptions
│   │   │       ├── ResourceNotFoundException.java
│   │   │       └── BookingConflictException.java
│   │   │
│   │   └── resources/
│   │       ├── application.properties            # App configuration
│   │       ├── static/
│   │       │   ├── css/style.css                 # Stylesheet
│   │       │   └── js/app.js                     # Client-side JS
│   │       └── templates/                        # Thymeleaf HTML pages
│   │           ├── login.html
│   │           ├── dashboard.html
│   │           ├── add-reservation.html
│   │           ├── reservation-profile.html
│   │           ├── billing.html
│   │           ├── help.html
│   │           └── fragments/
│   │               └── layout.html               # Shared sidebar/topbar
│   │
│   └── test/
│       ├── java/com/oceanview/resort/
│       │   ├── OceanViewResortApplicationTests.java
│       │   ├── service/
│       │   │   ├── ReservationServiceTest.java
│       │   │   ├── BillingServiceTest.java
│       │   │   ├── BillFactoryTest.java
│       │   │   └── UserServiceTest.java
│       │   ├── controller/
│       │   │   └── ReservationApiControllerTest.java
│       │   └── repository/
│       │       └── ReservationModelTest.java
│       └── resources/
│           └── application-test.properties
```

---

## 7. REST API Endpoints

The REST API enables distributed access (web services requirement). All endpoints are under `/api/v1/`.

### Reservations

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/reservations` | Get all reservations |
| `GET` | `/api/v1/reservations/{number}` | Get specific reservation |
| `POST` | `/api/v1/reservations` | Create new reservation |
| `PUT` | `/api/v1/reservations/{number}` | Update reservation |
| `PATCH` | `/api/v1/reservations/{number}/status?status=CHECKED_IN` | Update status |
| `DELETE` | `/api/v1/reservations/{number}` | Cancel reservation |
| `GET` | `/api/v1/reservations/search?name=John` | Search by guest name |

### Billing

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/billing/{reservationNumber}` | Get/generate bill |

### Statistics

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/stats` | Get dashboard statistics |

### Example: Create a Reservation via API

```bash
curl -X POST http://localhost:8080/api/v1/reservations \
  -H "Content-Type: application/json" \
  -d '{
    "guestName": "John Smith",
    "address": "123 Main St, London, UK",
    "contactNumber": "+44 20 1234 5678",
    "email": "john@example.com",
    "roomType": "DELUXE_OCEAN_VIEW",
    "checkInDate": "2025-06-01",
    "checkOutDate": "2025-06-05"
  }'
```

### Example: Get a Bill via API

```bash
curl http://localhost:8080/api/v1/billing/RES-8821
```

---

## 8. Database Configuration

### Default: H2 Embedded Database (Development)

The application uses H2 by default. Data is stored in `./data/oceanview_db`. No additional setup is needed.

### Switching to MySQL (Production)

1. **Install MySQL** and create a database:

```sql
CREATE DATABASE oceanview_resort;
```

2. **Edit `application.properties`** - Comment out the H2 section and uncomment the MySQL section:

```properties
# Comment these:
# spring.datasource.url=jdbc:h2:file:./data/oceanview_db
# spring.datasource.driverClassName=org.h2.Driver

# Uncomment these:
spring.datasource.url=jdbc:mysql://localhost:3306/oceanview_resort?useSSL=false&serverTimezone=UTC&allowPublicKeyRetrieval=true
spring.datasource.driverClassName=com.mysql.cj.jdbc.Driver
spring.datasource.username=root
spring.datasource.password=your_password
spring.jpa.database-platform=org.hibernate.dialect.MySQLDialect
```

3. **Restart** the application. Tables will be auto-created by Hibernate.

---

## 9. Git & GitHub Setup

### Initialize Local Repository

```bash
cd "D:\Assignment\CA Researchers\45\2 - CIS6003\OceanViewResort"
git init
git add .
git commit -m "Initial commit - Ocean View Resort Reservation System v1.0.0"
```

### Create GitHub Repository

1. Go to https://github.com/new
2. Create a **public** repository named `OceanViewResort`
3. Link and push:

```bash
git remote add origin https://github.com/YOUR_USERNAME/OceanViewResort.git
git branch -M main
git push -u origin main
```

### Version Control Workflow (Feature Branching)

```bash
# Create a feature branch
git checkout -b feature/add-reservation

# Make changes, then commit
git add .
git commit -m "Add reservation form with validation"

# Push branch
git push -u origin feature/add-reservation

# Merge back to main
git checkout main
git merge feature/add-reservation
git push origin main
```

### Suggested Commit History for Multiple Versions

```bash
# Version 1.0.0 - Core structure
git commit -m "v1.0.0 - Project setup with Spring Boot and entity models"

# Version 1.0.1 - Repository and service layer
git commit -m "v1.0.1 - Add repository interfaces and service classes"

# Version 1.1.0 - Controllers and templates
git commit -m "v1.1.0 - Add web controllers and Thymeleaf templates"

# Version 1.1.1 - REST API
git commit -m "v1.1.1 - Implement RESTful API endpoints for distributed access"

# Version 1.2.0 - Testing and CI/CD
git commit -m "v1.2.0 - Add 40 unit tests and GitHub Actions CI/CD pipeline"
```

### GitHub Actions CI/CD

The CI/CD pipeline (`.github/workflows/ci.yml`) automatically:
1. Builds the project on every push to `main` or `develop`
2. Runs all 40 test cases
3. Packages the application JAR
4. Uploads the build artifact

---

## 10. Troubleshooting

### Port 8080 Already In Use

```bash
# Find the process using port 8080
netstat -ano | findstr :8080

# Kill the process (replace PID with actual number)
taskkill /PID <PID> /F
```

Or change the port in `application.properties`:

```properties
server.port=9090
```

### Maven Build Fails

```bash
# Clean and rebuild
mvn clean install -DskipTests -U
```

The `-U` flag forces Maven to update snapshots and re-download dependencies.

### Java Version Mismatch

Ensure `JAVA_HOME` points to JDK 17+:

```bash
echo %JAVA_HOME%
java -version
```

### H2 Database Lock Error

If you see `Database may be already in use`, delete the lock file:

```bash
del data\oceanview_db.mv.db
del data\oceanview_db.trace.db
```

Then restart the application.

### Templates Not Refreshing

During development, Thymeleaf caching is disabled. If templates still show old content, try:

```bash
mvn clean spring-boot:run
```

---

## Room Rates Reference

| Room Type | Rate Per Night (USD) | Max Occupancy |
|-----------|---------------------|---------------|
| Single | $100.00 | 1 |
| Double | $150.00 | 2 |
| Deluxe Ocean View | $200.00 | 3 |
| Deluxe Ocean Suite | $250.00 | 2 |
| Family Suite | $300.00 | 5 |

## Billing Formula

```
Room Charges    = Number of Nights x Rate Per Night
Service Charge  = 10% of Room Charges
Tourism VAT     = 8% of Room Charges
─────────────────────────────────────────────────────
Total Amount    = Room Charges + Service Charge + VAT
```

---

**Ocean View Resort** | Seafront Road, Galle 80000, Sri Lanka | System v1.2.0
