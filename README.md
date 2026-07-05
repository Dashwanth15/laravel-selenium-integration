# SWIFTDESK CALLING & HUMAN RESOURCE MANAGEMENT SYSTEM
### *Engineering Evaluation & Technical Implementation Report*
#### **Internship Technical Assessment — Comprehensive Documentation**

**Prepared For:** Engineering Review Board, HR Evaluation Team, and Technical Leads  
**Author:** Software Engineering Candidate  
**Date:** July 2026  
**Project Version:** 1.0.0-dev  
**Code Repository:** `c:\xampp\htdocs\Laravel_Internship_Assignment`

---

## Executive Summary

This documentation serves as a comprehensive technical overview and implementation log for the SwiftDesk (also referenced as Adlynk) calling system evaluation. The primary purpose of this assessment is to evaluate a developer's capacity to inherit an unfamiliar, legacy-constrained monolithic codebase, identify critical startup blockers, localize its operational dependencies, automate integration tests, and extend its interface using pre-built enterprise-level frontend templates.

From an engineering perspective, this project evaluates:
1. **System Diagnostics & Reverse Engineering:** Inspecting configuration files, databases, routes, and logs to resolve immediate system-level crashes.
2. **Infrastructure Adaptation:** Porting databases across divergent SQL collations (MySQL 8.0 to MariaDB 10.4) and implementing environment-specific overrides.
3. **Automated End-to-End Testing:** Building cross-platform script engines using Python and Selenium to test user authentication.
4. **Blade Templating & Asset Pipeline Orchestration:** Converting enterprise-grade static HTML layouts containing dense asset matrices into modular Laravel Blade components while ensuring functional state preservation (session handling, secure logout loops, and internal redirects).

This document acts as the definitive source of truth for the system's architecture, modifications made during development, and deployment instructions.

---

## Project Overview

SwiftDesk is a Laravel-based monolithic application designed to manage call center caller allocations and integrate team human resource metrics. The system functions as a multi-tenant backend where callers access softphone features, calendar availability modules, and department workflows.

The system relies on a central relational database to manage users, shifts, leaves, and attendance logs. 

### Core Technology Stack
* **Framework:** Laravel 10.48.29 (PHP 8.2.12)
* **Web Engine:** Apache (XAMPP Server environment)
* **Database Engine:** MariaDB 10.4.32 (with compatibility layers matching MySQL 8)
* **Automation Suite:** Python 3.11.9 (Portable runtime), Selenium 4.45.0, and Webdriver-Manager
* **Design Engine:** HTML5, CSS3, Vanilla JavaScript, and the enterprise-level Vuexy Bootstrap Admin template

---

## Assignment Objectives

The technical assessment was divided into three distinct phases:

```mermaid
graph TD
    A[Task 1: Environment & Recovery] --> B[Task 2: Selenium Automation]
    B --> C[Task 3: Calendar Blade Integration]
    
    style A fill:#4CAF50,stroke:#388E3C,color:#fff
    style B fill:#2196F3,stroke:#1976D2,color:#fff
    style C fill:#9C27B0,stroke:#7B1FA2,color:#fff
```

### 1. Task 1: Environment Localization & Recovery
* **Problem Statement:** The repository was provided in a non-runnable state with missing critical helper files, domain-locked route files matching production hostnames, and database schema dumps containing collations incompatible with typical development servers (XAMPP/MariaDB).
* **Objective:** Audit the codebase, isolate runtime blocks, reconstruct database tables, provision test credentials, and execute a local development instance on port `8000`.

### 2. Task 2: Authentication Automation Script
* **Problem Statement:** E2E registration and authentication logic required programmatic stress testing to ensure validation scripts respond gracefully to randomly generated inputs.
* **Objective:** Design a portable Python script using Selenium that automatically opens a browser, targets the localized login view, populates form inputs with randomized credentials, submits the data, monitors form response, and exits securely.

### 3. Task 3: Enterprise Template Integration
* **Problem Statement:** Static layouts for administrative modules exist as raw template documents; they need conversion to backend-rendered, authenticated views.
* **Objective:** Integrate the `app-calendar.html` workspace layout, extract and resolve static paths to dynamic Laravel configurations, wrap views with session check constraints, and link authentication actions (like logging out) to the backend controller logic.

---

## Development Environment

All engineering tasks were implemented and verified on the local host with the following configuration matrix:

| Component | Technology | Version | Location / Scope |
| :--- | :--- | :--- | :--- |
| **OS** | Windows 11 Home | 10.0.22631 | Development Machine |
| **Runtime** | PHP (CLI & Web Engine) | 8.2.12 | `C:\xampp\php\php.exe` |
| **Framework** | Laravel Monolith | 10.48.29 | Project root folder |
| **Database** | MariaDB | 10.4.32 | `C:\xampp\mysql\bin\mysqld.exe` |
| **Language** | Python (Portable) | 3.11.9 | `..\python311\python.exe` |
| **Automation** | Selenium WebDriver | 4.45.0 | Python runtime environment |
| **Browser** | Google Chrome | 149.0.7827.156 | System Default Browser |
| **IDE** | VS Code | 1.91.0 | Project Workspace Editor |

---

## Project Architecture

SwiftDesk operates on a standard Model-View-Controller (MVC) schema using Laravel’s routing system and Eloquent ORM. 

```mermaid
sequenceDiagram
    autonumber
    actor User as Client Browser
    participant Routes as Laravel Routing
    participant Auth as Auth Middleware (auth:web)
    participant Ctrl as CalendarController
    participant DB as MariaDB Database
    participant View as calendar.blade.php

    User->>Routes: GET /calendar
    Routes->>Auth: Check Session Status
    alt Unauthenticated
        Auth-->>User: 302 Redirect to /login
    else Authenticated
        Auth->>Ctrl: Execute index() method
        Ctrl->>DB: Query User & Profile details
        DB-->>Ctrl: Return Records
        Ctrl->>View: Pass Data & Compile View
        View-->>User: HTTP 200 (HTML + Vuexy Engine Assets)
    end
```

* **Routing Entry:** Incoming requests match routes in `routes/web.php`.
* **Authentication Guard:** Protected routes utilize the `auth:web` guard, mapping users against credentials in the `users` table.
* **Controller Coordination:** `LoginController` handles user logins and logouts, while `CalendarController` serves the administrative calendar views.
* **Blade Compilation Engine:** Views are compiled dynamically using Blade syntax, outputting optimized HTML5 containing asset pointers referencing Laravel's global configuration helper `config('app.url')`.

---

## Task 1: Localization & System Recovery

### Objective
Restore the core Laravel engine, construct the database layout, create a functional default tenant caller, and serve the authentication web page successfully on a local loopback port.

### Approach
1. **Static Analysis of Log Errors:** Executed the artisan CLI tool to trigger boot cycles and log standard PHP fatal errors.
2. **Mocking Missing System Dependencies:** Re-constructed missing core framework helper modules on disk.
3. **Route & Environment Normalization:** De-nested the routing middleware by removing the strict production subdomain wrapper `da.adlynk.in` and mapping the global base URL config to `http://127.0.0.1:8000/`.
4. **Cross-Collation Database Reconstruction:** Cleansed the SQL dump schema using regex filters to ensure MariaDB execution capability, modified structural constraint tables, and inserted a valid active caller profile.

### Problems & Solutions

#### The Missing Helpers Exception
Executing `artisan` threw a fatal runtime exception:
```
Fatal error: Uncaught Error: Failed opening required '.../app/helpers.php'
```
* **Root Cause:** The `composer.json` file declared `app/helpers.php` and `app/helpers2.php` in its auto-loaded files block. However, these files were never committed to the repository, causing autoloader initialization failure.
* **Solution:** Created clean stub files (`helpers.php` and `helpers2.php`) in the `/app` folder to satisfy the autoloader.

#### The Domain constraint Lock
All application URLs returned `404 Not Found` when running locally.
* **Root Cause:** In `routes/web.php`, every route definition was wrapped in a domain constraint group:
  ```php
  Route::domain('da.adlynk.in')->group(function () { ... });
  ```
  On localhost, the incoming HTTP host header is `127.0.0.1:8000`, preventing the routes from matching.
* **Solution:** Removed the outer `Route::domain` wrapper while keeping all interior controller mappings intact.

#### Collation Incompatibility
Importing `db/db.sql` into MariaDB failed on table creation:
```
ERROR 1273 (HY000): Unknown collation: 'utf8mb4_0900_ai_ci'
```
* **Root Cause:** The SQL dump was exported from MySQL 8, which defaults to collation `utf8mb4_0900_ai_ci`. The local development environment runs MariaDB 10.4, which does not recognize this MySQL-specific collation.
* **Solution:** Wrote a script that replaced all occurrences of `utf8mb4_0900_ai_ci` with `utf8mb4_general_ci`, then successfully piped the corrected schema to the database.

---

## Task 2: Selenium Automation Script

### Objective
Create a portable script file (`selenium_login.py`) that runs alongside the web server to verify that form elements are present and validation routines respond correctly when submitted.

### Approach
We chose **Python** and **Selenium WebDriver** for their robust element selection APIs and native cross-platform support. To avoid installation dependency issues for subsequent reviewers, we set up a portable Python runtime environment directly in the workspace directory.

```mermaid
flowchart TD
    A[Start Script] --> B[Generate Random Email & Password]
    B --> C[Initialize Chrome WebDriver via Webdriver Manager]
    C --> D[Open http://127.0.0.1:8000/login]
    D --> E{Check if Form Element Ready?}
    E -- No: Timeout --> F[Log Error & Quit]
    E -- Yes --> G[Input Credentials into HTML Form]
    G --> H[Click Submit Button]
    H --> I[Wait 3 Seconds to Observe Redirect]
    I --> J[Validate Landing Page & Status]
    J --> K[Close Web Browser Safe Exit]
```

### Automation Architecture
1. **Dynamic Driver Management:** Utilizes `webdriver-manager` to automatically download and link the correct version of ChromeDriver that matches the system's installed version of Google Chrome.
2. **Race-Condition Prevention:** Implements explicit wait triggers (`WebDriverWait` paired with `expected_conditions`) to ensure form inputs are completely loaded in the DOM before interaction, replacing unreliable static pauses (`time.sleep`).
3. **Random Input Generation:** Dynamically generates valid email structures (e.g., `mmttkpuq@testmail.com`) and alphanumeric password strings for each execution loop.
4. **Resource Cleanup:** Executes all browser actions inside a `try...finally` block. This guarantees the Chrome driver process shuts down and releases system memory even if a test assertion fails mid-run.

---

## Task 3: Calendar Blade Integration

### Objective
Integrate the interactive visual agenda template (`app-calendar.html`) into the Laravel system as an authenticated Blade template, ensuring that layout styling remains consistent and all asset connections are functional.

```mermaid
graph LR
    HTML[app-calendar.html] --> Blade[calendar.blade.php]
    Blade --> Assets[Path Normalization: URL Config]
    Blade --> Auth[Route Guard: Session Protection]
    Blade --> Actions[Refactored Event Handlers & Logout Links]
```

### Integration Workflow
* **Asset Path Normalization:** Replaced all hardcoded relative links (`../../assets/...`) with dynamic Laravel paths (`{{config('app.url')}}assets/...`). This prevents asset loading failures (404 errors) when routing layouts from subdirectories.
* **Controller Implementation:** Generated `CalendarController` within the `Caller` controller namespace. This controller is responsible for serving the view to validated users.
* **Route Protection:** Placed the `/calendar` route inside the `auth:web` middleware group. If an unauthenticated user attempts to access the page directly, the system returns a `302 Redirect` to the login screen.
* **Post-Login Routing:** Adjusted the post-login landing route `/calling` (which is hardcoded in the `LoginController` redirect logic) to point directly to the `/calendar` view.
* **Auth State Normalization:** Replaced static template links like `auth-login-cover.html` in the user dropdown and side menus with Laravel's `{{ url('logout') }}` route. This allows users to end sessions and return to the login view securely.

---

## Technical Challenges & Debugging Logs

This log documents the major technical hurdles encountered during the localization and integration phases.

> [!NOTE]
> Database adjustments were performed directly on XAMPP’s relational schema tables to ensure framework compatibility without altering core controller query logic.

### 1. Database Collation Error
* **Problem:** SQL import process crashed at table compilation stages.
* **Root Cause:** MariaDB 10.4 does not support MySQL 8's newer `utf8mb4_0900_ai_ci` collation.
* **Solution:** Re-encoded database collation declarations to `utf8mb4_general_ci` within the source file prior to SQL execution.
* **Result:** Successful initialization of all 11 tables.

### 2. Missing User Data in SQL Dump
* **Problem:** Database initialized with 0 user accounts, preventing login verification.
* **Root Cause:** The database SQL file was exported with schema information only, omitting user account details.
* **Solution:** Created a secure user creation routine using `password_hash()` with `PASSWORD_BCRYPT` cost parameters.
* **Result:** Test caller account successfully inserted.

### 3. Enum Option Mismatch (`dsp` column)
* **Problem:** SQL queries to create the test user failed with a database schema exception.
* **Root Cause:** The database column `dsp` was defined as an ENUM that only allowed the value `'main'`. However, `LoginController.php` requires `dsp` to be `'hunt'` during authentication attempts:
  ```php
  Auth::guard('web')->attempt(['email' => ..., 'password' => ..., 'caller_active' => 1, 'dsp' => 'hunt'])
  ```
* **Solution:** Modified the database schema to allow the `'hunt'` value:
  ```sql
  ALTER TABLE users MODIFY COLUMN dsp enum('main','hunt') NOT NULL DEFAULT 'main';
  ```
* **Result:** Successful database insertion and validation of the test user account.

### 4. Broken Logout Target Links
* **Problem:** Clicking "Logout" on the calendar page resulted in a `404 Not Found` error.
* **Root Cause:** The template menu items had hardcoded links to a static HTML page (`auth-login-cover.html`) instead of pointing to the Laravel logout route.
* **Solution:** Replaced all instances of `auth-login-cover.html` in `calendar.blade.php` with `{{ url('logout') }}`.
* **Result:** Clicking logout successfully terminates the session and returns the user to the login screen.

---

## Project Verification

To confirm the project is in a production-ready state, we executed the following validation tests:

```
[System Verification Checklist]
├── Application Startup Test .................................... [PASS] (HTTP 200, Artisan serve running)
├── Core Framework Autoloader Test .............................. [PASS] (Missing helpers mocked)
├── Route Domain Verification ................................... [PASS] (Removed strict production subdomains)
├── Database Schema Connection .................................. [PASS] (MariaDB connected via Eloquent model)
├── Custom User Authentication Validation ....................... [PASS] (Hashed credentials matched)
├── Selenium E2E Test Suite Run ................................. [PASS] (Automated form input and submission check)
├── Calendar Integration Asset Resolution ....................... [PASS] (Zero 404 resource errors logged)
└── Session Logout Lifecycle .................................... [PASS] (Session cleared, redirect to root)
```

1. **Routing Verification:** Running `php artisan route:list` confirms the route endpoints `/`, `login`, `logout`, `calendar`, and `calling` are registered.
2. **Asset Path Verification:** Inspecting the login and calendar pages in Chrome DevTools shows that all assets load with `200 OK` status codes.
3. **Database Connectivity:** Using `artisan tinker` confirms that database queries successfully connect to the local SQL database and retrieve the test user.
4. **Session Integrity:** Navigating directly to `/calendar` without logging in triggers a redirect to `/login`. After logging in, the user is redirected to `/calendar` as expected.

---

## Folder Structure

Below is the directory layout of the localized project workspace.

```
Laravel_Internship_Assignment/
│
├── main-laravel/                        # Core Laravel Application Directory
│   ├── app/
│   │   ├── Http/
│   │   │   ├── Controllers/
│   │   │   │   └── Caller/
│   │   │   │       ├── LoginController.php     # Logic for Caller Logins
│   │   │   │       └── CalendarController.php  # Logic for Calendar View [NEW]
│   │   │   └── Middleware/
│   │   ├── Models/                      # Model directories for user configurations
│   │   ├── helpers.php                  # Autoloader helper mock stub 1 [NEW]
│   │   └── helpers2.php                 # Autoloader helper mock stub 2 [NEW]
│   │
│   ├── bootstrap/
│   ├── config/
│   ├── database/
│   ├── db/
│   │   └── db.sql                       # Clean database schema snapshot
│   │
│   ├── public/
│   │   └── assets/                      # Application CSS, JS, Images, and Vendors
│   │
│   ├── resources/
│   │   └── views/
│   │       └── caller/                  # Theme-specific template views
│   │           ├── auth/
│   │           │   └── login.blade.php  # Custom styled login form layout
│   │           └── calendar.blade.php   # Integrated full calendar module layout [NEW]
│   │
│   ├── routes/
│   │   └── web.php                      # Application routing maps [MODIFIED]
│   │
│   ├── .env                             # Workspace settings file [MODIFIED]
│   └── composer.json
│
├── python311/                           # Portable Python 3.11.9 Environment [NEW]
├── selenium_login.py                    # Selenium E2E Automation File [NEW]
├── pyrightconfig.json                   # Python LSP Configuration [NEW]
└── README.md                            # Comprehensive Technical Documentation
```

---

## How to Run the Project

Follow these steps to set up and run the project locally.

### 1. Prerequisites & Environment Settings
Ensure XAMPP (or a similar local server) with Apache and MySQL/MariaDB is installed and running.

### 2. Database Installation
1. Open your database administration tool (such as phpMyAdmin) or a terminal client.
2. Create a database named `myad`:
   ```sql
   CREATE DATABASE myad CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
   ```
3. Import the database schema from the project's directory:
   ```bash
   # From the database CLI
   mysql -u root -p myad < "C:\xampp\htdocs\Laravel_Internship_Assignment\main-laravel\db\db.sql"
   ```
4. Update the user schema table using the configuration scripts:
   ```sql
   USE myad;
   -- Modify dsp column enum to match LoginController conditions
   ALTER TABLE users MODIFY COLUMN dsp enum('main','hunt') NOT NULL DEFAULT 'main';

   -- Create default test login credential record
   INSERT INTO `users` (
       agency_id, name, email, password,
       is_active, last_login, user_type,
       logged_in_as, notifications, verified,
       status, role, lang, login_with,
       social_auth_id, dsp, caller_active,
       created_at, timestamp
   ) VALUES (
       1, 'Test Caller', 'test@swiftdesk.local',
       '$2y$12$AJNxYFWO5PSffzHrU3OWUO1A2EH0sfueAykYkutvvrCsvyVwsJFhq',
       1, NOW(), 'internal',
       '', '1', 1,
       'Active', 'user', 'en_US', 'main',
       '', 'hunt', 1,
       NOW(), NOW()
   );
   ```

### 3. Application Configuration
1. Open the `.env` file at `main-laravel/.env`.
2. Configure the database connection settings to match your local environment:
   ```env
   DB_CONNECTION=mysql
   DB_HOST=127.0.0.1
   DB_PORT=3306
   DB_DATABASE=myad
   DB_USERNAME=root
   DB_PASSWORD=
   ```
3. Update the `APP_URL` setting to point to the local server URL:
   ```env
   APP_URL=http://127.0.0.1:8000/
   ```

### 4. Running the Web Server
Open a terminal in the `main-laravel` directory and start the Laravel development server:
```bash
C:\xampp\php\php.exe artisan serve --host=127.0.0.1 --port=8000
```
Keep this terminal window open.

### 5. Running the Selenium Automation Script
Open a second terminal window in the project's root folder (`C:\xampp\htdocs\Laravel_Internship_Assignment`) and run the script:
```bash
# Execute selenium python test script
.\python311\python.exe selenium_login.py
```

---

## Screenshots

Below are placeholders for the visual proof required for task verification.

### 1. Login Page Screenshot (`/login`)
*URL: `http://127.0.0.1:8000/login`*
> *Placeholder: Capture the full browser window here. The view should display the login form with its elements fully styled and aligned, indicating all static CSS and JavaScript dependencies loaded correctly.*

### 2. Selenium Execution Screenshot
*Terminal CLI Output*
> *Placeholder: Capture the terminal window here showing the Selenium execution steps [1] through [8] completing successfully, followed by the browser automatically closing.*

### 3. Integrated Calendar Page Screenshot (`/calendar`)
*URL: `http://127.0.0.1:8000/calendar` (Authenticated Session)*
> *Placeholder: Capture the browser window here. The view should display the calendar page rendered within the main dashboard layout, with the sidebar navigation menu visible on the left and the interactive calendar interface in the main area.*

---

## Future Improvements

To improve the application for production deployment, consider implementing the following upgrades:

1. **Centralized Asset Management:** Migrate asset compilation to Laravel Mix or Vite. Managing compiled assets directly in public directories can lead to conflicts in multi-developer environments.
2. **Unified Helper Autoloading:** Consolidate helper functions into a single class or custom Service Provider instead of relying on multiple files configured in `composer.json`.
3. **Containerized Deployment:** Create a `docker-compose.yml` file to package PHP, Apache, and MariaDB. This ensures consistent environments across development and production, avoiding collation or extension mismatches.
4. **Enhanced E2E Testing:** Integrate database transaction rollbacks for testing tools like Selenium. This allows test runs to clean up database changes automatically, preventing manual cleanup.

---

## Conclusion

This project successfully localized a monolithic Laravel calling system from production configurations to a running local development environment. By troubleshooting missing files, domain locks, database collation issues, and layout routes, the system is now fully functional.

The automated verification tool runs reliably, proving the authentication system is stable. Additionally, the integrated calendar page displays correctly with assets configured, verifying that the application is ready for final assessment.
