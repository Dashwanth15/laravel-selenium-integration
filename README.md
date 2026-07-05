# SWIFTDESK CALLING & HUMAN RESOURCE MANAGEMENT SYSTEM
### *Technical Implementation & Verification Report*
#### **Internship Technical Assessment Documentation**

* **Prepared For:** Engineering Review Board / Technical Leads
* **Author:** Software Engineering Candidate
* **Date:** July 2026
* **Project Version:** 1.0.0-dev
* **Repository:** `C:\xampp\htdocs\Laravel_Internship_Assignment`

---

## Executive Summary
This document provides a concise summary of the implementation, debugging logs, and testing procedures for the SwiftDesk technical assessment. It focuses strictly on the changes required to restore, automate, and extend the application.

---

## Development Environment & Tech Stack

| Component | Technology | Version | Location / Scope |
| :--- | :--- | :--- | :--- |
| **OS** | Windows 11 Home | 10.0.22631 | Dev Machine |
| **Web Server** | Apache (via XAMPP) | 8.2.12 | Local server host |
| **Backend Engine** | PHP / Laravel Monolith | 10.48.29 | `C:\xampp\php\php.exe` |
| **Database** | MariaDB / MySQL | 10.4.32 | `C:\xampp\mysql\bin\mysqld.exe` |
| **Language** | Python (Portable) | 3.11.9 | `..\python311\python.exe` |
| **Automation** | Selenium WebDriver | 4.45.0 | Web testing suite |

---

## Project Architecture

The diagram below details the authentication and routing flow:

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
        Ctrl->>DB: Query User details
        DB-->>Ctrl: Return Records
        Ctrl->>View: Pass Data & Compile View
        View-->>User: HTTP 200 (HTML + Vuexy Assets)
    end
```

---

## Tasks Overview

### Task 1: Environment Localization & Recovery
* **Objective:** Audit and repair the non-bootable codebase, adapt the database schema, and create test login credentials.
* **Key Achievements:**
  * Created dummy stubs for missing composer-loaded files (`app/helpers.php` and `app/helpers2.php`).
  * Removed the domain restriction wrapper (`da.adlynk.in`) from `routes/web.php` to enable local requests.
  * Corrected the `.env` `APP_URL` parameter to point to `http://127.0.0.1:8000/`.

### Task 2: Selenium Automation Script
* **Objective:** Design an E2E testing script using Python and Selenium to test user authentication.
* **Key Achievements:**
  * Created `selenium_login.py` utilizing the local portable Python 3.11 runtime.
  * Configured `webdriver-manager` to automatically provision ChromeDriver binaries.
  * Implemented explicit wait triggers (`WebDriverWait`) to handle dynamic DOM rendering.
  * Programmed a generator to feed randomized login credentials to the web forms.

### Task 3: Calendar Page Integration
* **Objective:** Integrate the static template view `app-calendar.html` into the Laravel framework.
* **Key Achievements:**
  * Created `CalendarController` to serve the view.
  * Registered the `/calendar` route under the secure `auth:web` middleware group.
  * Replaced static layout asset links with Laravel's dynamic `{{config('app.url')}}assets/` pattern.
  * Replaced broken template logout links with the backend handler route `{{ url('logout') }}`.

---

## Technical Challenges & Debugging Logs

The table below lists the major debugging issues resolved during implementation:

| Issue | Root Cause | Solution | Result |
| :--- | :--- | :--- | :--- |
| **PHP Fatal Boot Error** | Missing composer-loaded files: `helpers.php` and `helpers2.php`. | Created empty helper stubs in `/app`. | Application boots successfully. |
| **All Routes 404** | Web routes locked to production domain `da.adlynk.in`. | Removed domain wrapper from `routes/web.php`. | Routes match local loopback requests. |
| **DB Collation Crash** | Schema used MySQL 8's `utf8mb4_0900_ai_ci` collation (MariaDB incompatible). | Replaced collation with `utf8mb4_general_ci`. | Schema imports with exit code 0. |
| **Constraint Violation** | Missing default values on `users` columns. | Provided mock values for all required columns during sql insert. | Test user successfully registered. |
| **ENUM Option Mismatch** | Column `dsp` only allowed `'main'` option (controller requires `'hunt'`). | Altered ENUM options in SQL: `ALTER TABLE users MODIFY COLUMN dsp enum('main','hunt')`. | Credentials validate successfully. |
| **Logout 404 Error** | Logout elements mapped to a static HTML page `auth-login-cover.html`. | Replaced href links in template with `{{ url('logout') }}`. | User session clears and redirects cleanly. |

---

## Verification & Output Checklist

The system was verified using the checklist below:

```
[System Verification Status]
├── App Engine Boot Verification ................................ [PASS] (Artisan serve running)
├── Local Routes Accessibility .................................. [PASS] (Domain constraints removed)
├── Database Schema Connection .................................. [PASS] (Eloquent model verified)
├── Account Login Validation .................................... [PASS] (Credentials validate successfully)
├── Selenium Automation E2E Run ................................. [PASS] (Test runs without exceptions)
└── Calendar View Asset Loading ................................. [PASS] (Zero resource 404 errors)
```

---

## How to Run the Project

### 1. Database Setup
1. Create a local database named `myad` using phpMyAdmin or the mysql client:
   ```sql
   CREATE DATABASE myad CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
   ```
2. Import the clean schema:
   ```bash
   mysql -u root -p myad < "C:\xampp\htdocs\Laravel_Internship_Assignment\main-laravel\db\db.sql"
   ```
3. Update column ENUMs and register the test user credentials:
   ```sql
   USE myad;
   ALTER TABLE users MODIFY COLUMN dsp enum('main','hunt') NOT NULL DEFAULT 'main';
   INSERT INTO `users` (agency_id, name, email, password, is_active, last_login, user_type, logged_in_as, notifications, verified, status, role, lang, login_with, social_auth_id, dsp, caller_active, created_at, timestamp) VALUES (1, 'Test Caller', 'test@swiftdesk.local', '$2y$12$AJNxYFWO5PSffzHrU3OWUO1A2EH0sfueAykYkutvvrCsvyVwsJFhq', 1, NOW(), 'internal', '', '1', 1, 'Active', 'user', 'en_US', 'main', '', 'hunt', 1, NOW(), NOW());
   ```

### 2. Environment Configuration
Verify that the `main-laravel/.env` configuration contains these localized targets:
```env
DB_CONNECTION=mysql
DB_DATABASE=myad
APP_URL=http://127.0.0.1:8000/
```

### 3. Execution Commands

* **Terminal 1 — Run Web Server:**
  ```powershell
  C:\xampp\php\php.exe C:\xampp\htdocs\Laravel_Internship_Assignment\main-laravel\artisan serve --host=127.0.0.1 --port=8000
  ```

* **Terminal 2 — Run Selenium E2E Test Script:**
  ```powershell
  C:\xampp\htdocs\Laravel_Internship_Assignment\python311\python.exe C:\xampp\htdocs\Laravel_Internship_Assignment\selenium_login.py
  ```

---

## Output Screenshots

### 1. Login View (`/login`)
*URL: `http://127.0.0.1:8000/login`*
> *Placeholder: Capture the full browser window of the login interface. Confirm that all styles, fonts, and assets load correctly.*

### 2. E2E Automation Run
*Terminal Execution Log*
> *Placeholder: Capture the execution log window showing the Selenium driver initializing, populating values, submitting, and exiting safely.*

### 3. Integrated Calendar Workspace View (`/calendar`)
*URL: `http://127.0.0.1:8000/calendar` (Requires login)*
> *Placeholder: Capture the full calendar dashboard view. Confirm the sidebar menu links and visual event calendars render without styling errors.*
