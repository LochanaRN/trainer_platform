# Trainer Management Platform — Architecture & Implementation Plan

> **Source Specification:** [instruction.txt](instruction.txt)  
> **Architecture Style:** Traditional Server-Side Rendered (SSR) Monolith using Python & Flask Blueprints  
> **Target Stack:** Python 3.x, Flask, Flask-SQLAlchemy, Flask-Login, Flask-WTF, Werkzeug, HTML5, CSS3, Bootstrap 5, Bootstrap Icons, Vanilla JavaScript (minimal)

---

## 1. Project Overview & Core Objectives

Build a centralized, enterprise-grade **Trainer Management Platform** enabling organizations to manage trainers, trainees, training programs, batches, schedules, attendance, performance, feedback, notifications, and analytical reports.

### Core Goals
- **Modular & Maintainable:** Clean separation of concerns via Flask Blueprints, SQLAlchemy models, WTForms, service/helper utilities, and Jinja2 template inheritance.
- **Secure by Design:** Backend-enforced Role-Based Access Control (RBAC), CSRF protection, Werkzeug password hashing, parameterized ORM queries, and validated file uploads.
- **Database Portability:** SQLite for initial local development with strict MySQL-compatible schema definitions (explicit `VARCHAR` lengths, standard foreign keys, proper indexes, and SQLAlchemy abstractions).
- **100% Functional SSR UI:** Every route, form, button, search, filter, sort, pagination control, and export performs real server-side operations—zero dummy buttons or client-side SPA frameworks.

---

## 2. Technology Stack & Strict Technical Constraints

### Backend Stack
| Component | Technology | Purpose |
| :--- | :--- | :--- |
| Language | Python 3.x | Core application runtime |
| Web Framework | Flask | Routing, Jinja2 SSR, Blueprints, configuration |
| ORM | Flask-SQLAlchemy | Models, relationships, queries, SQL injection prevention |
| Migrations | Flask-Migrate (Alembic) | Schema versioning & SQLite-to-MySQL migration support |
| Authentication | Flask-Login | Session management, `@login_required`, `current_user` |
| Forms & Security | Flask-WTF / WTForms | Form validation and CSRF protection |
| Cryptography | Werkzeug | Password hashing (`generate_password_hash`, `check_password_hash`) & `secure_filename` |
| Database (Dev / Prod) | SQLite / MySQL | SQLite initially; PyMySQL/MySQL-ready URI & schema |
| Config Management | `python-dotenv` | Environment-based secrets and configuration |

### Frontend Stack & Restrictions
- **Allowed:** HTML5, CSS3, Bootstrap 5, Bootstrap Icons, Jinja2 templates, standard HTML `<form>` submissions, and Vanilla JavaScript **only where required** (e.g., collapsible sidebar toggle, passing row IDs into Bootstrap confirmation modals, print trigger, minor UI interactions).
- **Strictly Prohibited:** React, Angular, Vue.js, Next.js, Nuxt.js, Tailwind CSS, jQuery, any other frontend framework, or building a REST API-based SPA frontend.
- **Bootstrap Usage:** Styling and responsive layout only. All HTML rendering is performed on the server via Jinja2.

---

## 3. System Architecture & Project Structure

### Architectural Layers
1. **Presentation Layer (`templates/`, `static/`):** Jinja2 templates extending `base.html`, Bootstrap 5 components, custom CSS visualizations (progress bars, CSS charts/cards), and print stylesheets.
2. **Routing / Controller Layer (`app/routes/`):** Modular Flask Blueprints handling HTTP requests, RBAC decorators, form processing, flash messaging, CSV streaming, and template rendering.
3. **Validation Layer (`app/forms/`):** Flask-WTF form classes defining field types, validators, and CSRF tokens.
4. **Business Logic / Utilities Layer (`app/utils/`, `app/services/`):** Custom RBAC decorators, schedule conflict checks, performance score calculation, CSV generation, file upload validators, and activity/notification loggers.
5. **Data Access Layer (`app/models/`):** Normalized SQLAlchemy models with constraints, relationships, indexes, and timestamps.

### Planned Folder Structure
*(Builds upon the recommended structure in `instruction.txt` and expands it to cover all 12 modules cleanly without gaps.)*

```text
trainer_management/
├── app/
│   ├── __init__.py                 # App factory (create_app), extension init, blueprints, error handlers
│   ├── models/
│   │   ├── __init__.py             # Exports all models for Flask-SQLAlchemy & migrations
│   │   ├── user.py                 # User model (auth, roles, activation status)
│   │   ├── trainer.py              # Trainer profile model
│   │   ├── trainee.py              # Trainee profile model
│   │   ├── program.py              # TrainingProgram model
│   │   ├── batch.py                # Batch & BatchTrainee models
│   │   ├── schedule.py             # TrainingSession model
│   │   ├── attendance.py           # Attendance model
│   │   ├── performance.py          # TrainerPerformance model
│   │   ├── feedback.py             # Feedback model
│   │   └── activity.py             # Notification & ActivityLog models
│   ├── forms/                      # WTForms / Flask-WTF classes per module
│   │   ├── __init__.py
│   │   ├── auth_forms.py
│   │   ├── trainer_forms.py
│   │   ├── trainee_forms.py
│   │   ├── program_forms.py
│   │   ├── batch_forms.py
│   │   ├── schedule_forms.py
│   │   ├── attendance_forms.py
│   │   ├── performance_forms.py
│   │   ├── feedback_forms.py
│   │   └── user_forms.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py                 # Login, logout, change password, forgot password, profile
│   │   ├── dashboard.py            # Admin, Manager & Trainer dashboards
│   │   ├── trainers.py             # Trainer CRUD, search/filter/sort/pagination, photo upload
│   │   ├── trainees.py             # Trainee CRUD, batch assignment, progress & history
│   │   ├── programs.py             # Training program CRUD & trainer assignment
│   │   ├── batches.py              # Batch CRUD, capacity & enrollment management
│   │   ├── schedules.py            # Training sessions, daily/weekly/monthly views, conflict detection
│   │   ├── attendance.py           # Mark attendance, history, percentages, CSV export
│   │   ├── performance.py          # Trainer KPI calculation, reviews & evaluations
│   │   ├── feedback.py             # Collect feedback, ratings, summaries & evaluation reports
│   │   ├── reports.py              # 9 analytics reports, filters, CSV export & printable views
│   │   ├── notifications.py        # Notification center, mark read, reminders
│   │   └── users.py                # User accounts, roles, activation, activity logs & settings
│   ├── templates/
│   │   ├── base.html               # Master layout (sidebar, topbar, breadcrumbs, flash, modals)
│   │   ├── errors/                 # 403.html, 404.html, 500.html
│   │   ├── auth/                   # login.html, profile.html, change_password.html, forgot_password.html
│   │   ├── dashboard/              # admin_dashboard.html, trainer_dashboard.html
│   │   ├── trainers/               # list.html, form.html, detail.html
│   │   ├── trainees/               # list.html, form.html, detail.html
│   │   ├── programs/               # list.html, form.html, detail.html
│   │   ├── batches/                # list.html, form.html, detail.html
│   │   ├── schedules/              # list.html (daily/weekly/monthly), form.html, detail.html
│   │   ├── attendance/             # mark.html, list.html, trainee_history.html, batch_summary.html
│   │   ├── performance/            # list.html, detail.html, evaluate.html
│   │   ├── feedback/               # list.html, form.html, summary.html
│   │   ├── reports/                # index.html, view_report.html, print_report.html
│   │   ├── notifications/          # list.html
│   │   └── users/                  # list.html, form.html, activity_logs.html, settings.html
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css           # Enterprise SaaS theme, CSS charts, print styles
│   │   ├── js/
│   │   │   └── main.js             # Minimal vanilla JS (sidebar toggle, modal data binding, print)
│   │   └── uploads/
│   │       └── trainers/           # Validated trainer profile photos
│   └── utils/
│       ├── __init__.py
│       ├── decorators.py           # @roles_required, @active_user_required
│       ├── helpers.py              # File upload validation, pagination helper, CSV builder, ID generators
│       ├── schedule_service.py     # Overlap & trainer conflict detection
│       ├── metrics_service.py      # Attendance % & trainer performance calculation
│       └── audit_service.py        # Helpers to create ActivityLog & Notification records
├── migrations/                     # Flask-Migrate directory
├── tests/                          # Unit and integration tests (pytest / unittest)
├── config.py                       # DevelopmentConfig, ProductionConfig, TestingConfig
├── seed.py                         # Database initialization & realistic sample seed data
├── requirements.txt                # Pinned Python dependencies
├── run.py                          # Application entry point
├── README.md                       # Setup, MySQL migration & run instructions
└── .env.example                    # Environment variable template
```

---

## 4. Role-Based Access Control (RBAC) & Security Plan

### Roles & Permissions Matrix
Permissions are enforced strictly on the **backend** via decorators (`@login_required`, `@roles_required(...)`) and **ownership checks** (e.g., verifying a Trainer owns the batch/session before allowing attendance marking or report submission).

| Feature / Module | Admin | Trainer | Manager *(Optional Role)* |
| :--- | :--- | :--- | :--- |
| Dashboard | Full org KPIs & activity | Own batches, sessions, stats | Org-wide read-only KPIs |
| User Management & Settings | Full CRUD, activate/deactivate | Own profile & password only | Own profile & password only |
| Trainer Management | Full CRUD, assign IDs, upload photos | View/update own profile only | Read-only view |
| Trainee Management | Full CRUD, assign to batches | View trainees in assigned batches | Read-only view |
| Training Programs | Full CRUD, assign trainers | View assigned programs | Read-only view |
| Batches | Full CRUD, assign trainer & trainees | View assigned batches | Read-only view |
| Training Schedules | Full CRUD, reschedule, cancel | View own schedule, update session details/notes | Read-only view |
| Attendance | View all, filter, export CSV | Mark & view attendance for assigned sessions | View & export CSV |
| Performance | View all, evaluate/review trainers | View own performance statistics | View metrics & reports |
| Feedback | View summaries, manage feedback | View own feedback summary | View summaries & reports |
| Reports & Analytics | Generate, filter, CSV & print all | View own session/performance reports | View, filter, CSV & print |
| Notifications & Logs | View notifications & full admin logs | View own notifications & activity | View notifications & metrics |

### Security Controls
- **Authentication & Sessions:** Flask-Login with `SESSION_COOKIE_HTTPONLY=True`, `SESSION_COOKIE_SAMESITE='Lax'`, `REMEMBER_COOKIE_HTTPONLY=True`, and `SESSION_COOKIE_SECURE` configurable via `.env`.
- **Password Storage:** Werkzeug `scrypt`/`pbkdf2:sha256` hashing; plaintext passwords are never stored or logged.
- **CSRF Protection:** Global `CSRFProtect(app)` via Flask-WTF on all POST/PUT/DELETE form submissions.
- **SQL Injection Prevention:** Exclusively SQLAlchemy ORM queries and bound parameters.
- **Secure File Uploads:** Validate file extension (`.jpg`, `.jpeg`, `.png`, `.webp`), verify image stream/MIME header, enforce max file size (`MAX_CONTENT_LENGTH`, e.g., 2 MB for avatars), rename with UUID + `secure_filename`, and store under `app/static/uploads/trainers/`.
- **Error Handling:** Custom `403`, `404`, and `500` error pages with transaction rollback (`db.session.rollback()`) on database exceptions.

---

## 5. Database Schema Design (12 Normalized Tables)

All models inherit common audit fields (`created_at`, `updated_at` in UTC) and follow MySQL-compatible typing (explicit string lengths, proper foreign keys, indexes, and unique constraints).

### Entity Relationship Diagram

```mermaid
erDiagram
    users ||--o| trainers : "links_to"
    trainers ||--o{ batches : "assigned_to"
    training_programs ||--o{ batches : "contains"
    batches ||--o{ batch_trainees : "enrolls"
    trainees ||--o{ batch_trainees : "enrolled_in"
    batches ||--o{ training_sessions : "has"
    trainers ||--o{ training_sessions : "conducts"
    training_sessions ||--o{ attendance : "tracks"
    trainees ||--o{ attendance : "recorded_for"
    trainers ||--o{ trainer_performance : "evaluated_in"
    users ||--o{ trainer_performance : "reviewed_by"
    trainers ||--o{ feedback : "receives"
    training_programs ||--o{ feedback : "rated_in"
    trainees ||--o{ feedback : "submits"
    batches ||--o{ feedback : "context_for"
    users ||--o{ notifications : "receives"
    users ||--o{ activity_logs : "performs"
```

### Table Specifications

1. **`users`**
   - `id` (PK), `username` (String(64), unique, indexed), `email` (String(120), unique, indexed), `password_hash` (String(255)), `full_name` (String(120)), `role` (String(20): `admin`, `trainer`, `manager`), `is_active` (Boolean, default True), `last_login_at` (DateTime), `created_at`, `updated_at`.
2. **`trainers`**
   - `id` (PK), `user_id` (FK -> `users.id`, unique, nullable=False or linked on creation), `trainer_code` (String(30), unique, indexed — Trainer ID e.g., `TRN-0001`), `full_name` (String(120)), `email` (String(120), unique, indexed), `phone` (String(30)), `gender` (String(20)), `date_of_birth` (Date), `address` (Text), `profile_photo` (String(255)), `qualification` (String(150)), `specialization` (String(150)), `skills` (Text), `experience_years` (Numeric(4,1) / Integer), `joining_date` (Date), `employment_status` (String(30): `active`, `on_leave`, `inactive`, `terminated`), `availability_status` (String(30): `available`, `busy`, `unavailable`), `is_active` (Boolean), `created_at`, `updated_at`.
3. **`trainees`**
   - `id` (PK), `trainee_code` (String(30), unique, indexed), `full_name` (String(120)), `email` (String(120), unique, indexed), `phone` (String(30)), `gender` (String(20)), `date_of_birth` (Date), `address` (Text), `department_or_org` (String(120)), `enrollment_date` (Date), `progress_percentage` (Float, default 0.0), `is_active` (Boolean, default True), `created_at`, `updated_at`.
4. **`training_programs`**
   - `id` (PK), `program_code` (String(30), unique, indexed), `name` (String(150), indexed), `description` (Text), `category` (String(100), indexed), `duration_hours` (Integer) / `duration_label` (String(50)), `required_skills` (Text), `learning_objectives` (Text), `start_date` (Date), `end_date` (Date), `status` (String(30): `planned`, `active`, `completed`, `archived`), `lead_trainer_id` (FK -> `trainers.id`, nullable=True), `is_active` (Boolean, default True), `created_at`, `updated_at`.
5. **`batches`**
   - `id` (PK), `batch_code` (String(30), unique, indexed), `name` (String(150), indexed), `program_id` (FK -> `training_programs.id`, indexed), `trainer_id` (FK -> `trainers.id`, indexed), `start_date` (Date), `end_date` (Date), `timing_slot` (String(100), e.g., `09:00 AM - 12:00 PM`), `max_capacity` (Integer), `status` (String(30): `upcoming`, `ongoing`, `completed`, `cancelled`), `created_at`, `updated_at`.
6. **`batch_trainees`** (Association Table with enrollment metadata)
   - `id` (PK), `batch_id` (FK -> `batches.id`, indexed), `trainee_id` (FK -> `trainees.id`, indexed), `enrolled_at` (DateTime), `enrollment_status` (String(30): `enrolled`, `completed`, `dropped`), `completion_percentage` (Float, default 0.0), `created_at`, `updated_at`.
   - **Unique Constraint:** `uq_batch_trainee (batch_id, trainee_id)` to prevent duplicate enrollments.
7. **`training_sessions`**
   - `id` (PK), `batch_id` (FK -> `batches.id`, indexed), `trainer_id` (FK -> `trainers.id`, indexed), `topic` (String(200)), `session_date` (Date, indexed), `start_time` (Time), `end_time` (Time), `location_or_link` (String(255)), `status` (String(30): `scheduled`, `ongoing`, `completed`, `rescheduled`, `cancelled`), `session_notes` (Text), `report_submitted` (Boolean, default False), `report_summary` (Text), `report_submitted_at` (DateTime), `created_at`, `updated_at`.
   - **Composite Index:** `(trainer_id, session_date, start_time, end_time)` for fast conflict detection.
8. **`attendance`**
   - `id` (PK), `session_id` (FK -> `training_sessions.id`, indexed), `trainee_id` (FK -> `trainees.id`, indexed), `marked_by_id` (FK -> `users.id`), `status` (String(20): `present`, `absent`, `late`, `excused`), `remarks` (String(255)), `marked_at` (DateTime), `created_at`, `updated_at`.
   - **Unique Constraint:** `uq_session_trainee (session_id, trainee_id)` to prevent duplicate attendance entries.
9. **`trainer_performance`**
   - `id` (PK), `trainer_id` (FK -> `trainers.id`, indexed), `evaluator_id` (FK -> `users.id`), `review_period` (String(50)), `completed_sessions_count` (Integer), `assigned_batches_count` (Integer), `avg_attendance_rate` (Float), `training_completion_rate` (Float), `report_submission_rate` (Float), `avg_feedback_rating` (Float), `overall_score` (Float), `evaluation_notes` (Text), `reviewed_at` (DateTime), `created_at`, `updated_at`.
10. **`feedback`**
    - `id` (PK), `trainer_id` (FK -> `trainers.id`, indexed), `program_id` (FK -> `training_programs.id`, indexed), `batch_id` (FK -> `batches.id`, nullable=True), `trainee_id` (FK -> `trainees.id`, indexed), `trainer_rating` (Integer, 1–5), `program_rating` (Integer, 1–5), `comments` (Text), `submitted_at` (DateTime), `created_at`, `updated_at`.
11. **`notifications`**
    - `id` (PK), `user_id` (FK -> `users.id`, indexed), `title` (String(150)), `message` (Text), `category` (String(40): `reminder`, `schedule_change`, `batch_assignment`, `attendance`, `system`), `link_url` (String(255)), `is_read` (Boolean, default False, indexed), `created_at`, `updated_at`.
12. **`activity_logs`**
    - `id` (PK), `user_id` (FK -> `users.id`, nullable=True, indexed), `action` (String(100), indexed), `entity_type` (String(60)), `entity_id` (Integer), `description` (Text), `ip_address` (String(45)), `created_at`, `updated_at`.

---

## 6. Detailed Module Specifications

### Module 1: Authentication & User Management
- Login/logout with Flask-Login, session timeout handling, and role-based redirects.
- Secure password hashing via Werkzeug; change password form requiring current password verification.
- Forgot password workflow (token-based reset screen / optional SMTP email integration configurable via `.env`).
- Admin user management: create users, assign roles (`admin`, `trainer`, `manager`), activate/deactivate accounts (preventing self-deactivation).
- Profile management for all authenticated users.

### Module 2: Admin, Manager & Trainer Dashboards
- **Admin / Manager Dashboard:**
  - KPI Cards: Total Trainers, Active Trainers, Total Trainees, Active Training Programs, Total Batches, Ongoing Training Sessions, Upcoming Training Sessions, Overall Attendance %.
  - CSS-based visualizations: Pure CSS/Bootstrap progress bars and horizontal bar charts (attendance distribution, batch capacity utilization, program status breakdown).
  - Tables: Recent Activities (`activity_logs`) and Upcoming Schedules (`training_sessions`).
- **Trainer Dashboard:**
  - Personal KPIs: Assigned Batches, Upcoming Sessions, Attendance Rate across batches, Personal Performance Score, Pending Session Reports.
  - Quick links to mark attendance and submit session reports.

### Module 3: Trainer Management
- Full CRUD + soft deactivation (`is_active=False`) and safe deletion checks (preventing destructive orphans).
- Auto-generated or validated unique `trainer_code` (e.g., `TRN-0001`).
- Profile photo upload with preview fallback avatar.
- All 15 required fields supported in forms, detail view, and database.
- Search (name, code, email, skills), sorting (name, experience, joining date), filtering (employment status, availability, specialization), and pagination (`paginate()`).

### Module 4: Trainee Management
- Register, edit, view profile, activate/deactivate trainees.
- Assign trainees to one or more batches (with capacity validation).
- View trainee profile with enrolled batches, session-by-session attendance history, attendance %, and overall training progress.
- Search, filter (status, batch), sort, and pagination.

### Module 5: Training Program Management
- Full CRUD + deactivate/delete for programs with all 9 required fields (`program_code`, `name`, `description`, `category`, `duration`, `start_date`, `end_date`, `learning_objectives`, `status`) plus `required_skills` and `lead_trainer`.
- Validation ensuring `end_date >= start_date`.
- Detail page listing linked batches, assigned trainers, and program feedback ratings.

### Module 6: Batch Management
- Full CRUD for batches (`batch_code`, `name`, `program`, `assigned_trainer`, `start_date`, `end_date`, `max_capacity`, `timing_slot`, `status`).
- Manage trainee roster inside batch detail page (enroll/remove trainees while enforcing `enrolled_count <= max_capacity`).
- Filter by program, trainer, and status; search and pagination.

### Module 7: Training Schedule Management
- Create, edit, reschedule, and cancel `TrainingSession` records linked to a batch and trainer.
- **Conflict Prevention Engine (`schedule_service.py`):**
  - On create/reschedule, reject overlapping time slots (`start_time < existing.end_time AND end_time > existing.start_time`) on the same `session_date` for the same `trainer_id` (excluding cancelled sessions and the current session ID on edit).
  - Also warn/block overlapping sessions for the same `batch_id`.
- **Views:** Daily agenda view, Weekly schedule grid, and Monthly calendar table rendered purely with Jinja2 + Bootstrap 5.
- **Trainer Session Updates:** Trainers can update session notes and submit post-session reports.

### Module 8: Attendance Management
- Batch/session-based bulk attendance marking form (`Present`, `Absent`, `Late`, `Excused` + optional remarks) via standard HTML POST form.
- Enforces `uq_session_trainee` uniqueness (upsert on re-edit of a session rather than creating duplicates).
- Views: Batch-wise attendance summary, Trainee attendance history, Trainer session attendance.
- Accurate percentage calculations: `(present + late_weighted_or_counted) / total_marked * 100` (clearly defined rule, e.g., `Present` + `Late` counted as attended, or explicit breakdown of all 4 statuses).
- Date & batch filters + one-click **CSV export**.

### Module 9: Trainer Performance Management
- Automated metrics aggregation (`metrics_service.py`):
  - Completed sessions count
  - Assigned batches count
  - Trainee attendance percentage across trainer's sessions
  - Training completion rate (completed sessions / scheduled non-cancelled sessions)
  - Session report submission rate (`report_submitted == True`)
  - Average trainee feedback rating
  - Weighted **Overall Performance Score** (0–100)
- Admin evaluation form to record periodic reviews, notes, and snapshot `TrainerPerformance` records.
- Trainer-wise performance detail page (accessible to Admin, Manager, and the Trainer themselves).

### Module 10: Feedback & Evaluation
- Record trainee feedback linked to `trainee`, `trainer`, `training_program`, and optional `batch`.
- 1–5 star ratings for both Trainer and Training Program + text comments.
- Feedback summary dashboards (average scores, rating distribution bars via CSS, recent comments) and evaluation report view.

### Module 11: Reports & Analytics
- Centralized Reports Hub covering all 9 required report types:
  1. Trainer Details
  2. Trainer Workload
  3. Trainer Performance
  4. Training Programs
  5. Batch Details
  6. Trainee Enrollment
  7. Attendance
  8. Training Completion
  9. Feedback & Evaluations
- Shared filter bar: **Date range (start/end), Batch, Trainer, Program**.
- **CSV Export** for every report via Python `csv` module + `Response(..., mimetype='text/csv')`.
- **Printable Reports:** Dedicated `@media print` CSS and clean print layout hiding sidebar/topbar/buttons.

### Module 12: Notifications & Activity Logs
- Automatic notification generation on key events:
  - Upcoming training reminders (generated on dashboard load / scheduled check for sessions within next 24–48 hours, deduplicated)
  - Schedule changes / cancellations / reschedules
  - New batch assignments for trainers
  - Missing/updated attendance alerts
- Topbar notification badge showing unread count + dedicated Notifications page with "Mark as Read" / "Mark All Read" POST actions.
- Audit trail (`activity_logs`) capturing user, action, target entity, timestamp, and IP address for Admin review and Trainer own-activity history.

---

## 7. UI/UX & Design Standards

- **Layout:** Fixed/collapsible left sidebar (`250px` desktop, Bootstrap Offcanvas/collapse on mobile), sticky top navbar (search/quick role badge, notification bell, user profile dropdown with Logout), dynamic breadcrumb trail, main content container.
- **Sidebar Navigation (Role-Filtered):**
  1. Dashboard
  2. Trainers
  3. Trainees
  4. Training Programs
  5. Batches
  6. Training Schedules
  7. Attendance
  8. Performance
  9. Feedback
  10. Reports
  11. Notifications
  12. User Management *(Admin only)*
  13. Settings *(Admin / Profile Settings)*
- **SaaS Polish & Consistency:**
  - Clean enterprise color palette (e.g., deep slate sidebar, crisp `#F8FAFC` background, primary indigo/blue accents, semantic Bootstrap badges for statuses).
  - Consistent header bar per page (Title + Breadcrumb + Primary Action Button).
  - Reusable Jinja2 macros for pagination, empty states, status badges, and delete confirmation modals.
  - Flash message alerts (`success`, `danger`, `warning`, `info`) with dismiss buttons.

---

## 8. Phased Implementation Roadmap

Each phase ends with runnable verification, unit/route testing, and user confirmation before proceeding.

| Phase | Scope & Key Deliverables | Verification Checkpoint |
| :--- | :--- | :--- |
| **Phase 1: Setup, Config, DB & Auth** | Folder structure, `requirements.txt`, `config.py`, `.env.example`, `app/__init__.py`, `User` model, `auth` blueprint, `base.html`, `login.html`, `profile.html`, `change_password.html`, `run.py`, initial `seed.py` (admin user). | App boots cleanly; SQLite DB created; CSRF active; login/logout/password change & hashing verified. |
| **Phase 2: RBAC & Dashboards** | `@roles_required` & ownership decorators, error handlers (`403`, `404`, `500`), `ActivityLog` & `Notification` models (base), Admin/Manager/Trainer dashboard routes & templates with KPI cards & CSS charts. | Unauthorized role access returns `403`; Admin and Trainer see role-specific dashboards. |
| **Phase 3: Trainer & Trainee Management** | `Trainer` & `Trainee` models, WTForms, photo upload validation, CRUD + soft deactivate, search/sort/filter/pagination, detail profiles. | Create/edit/deactivate/search/paginate trainers & trainees; photo upload restricts invalid types/sizes. |
| **Phase 4: Programs & Batches** | `TrainingProgram`, `Batch`, `BatchTrainee` models; CRUD routes & templates; assign trainers to programs/batches; enroll/remove trainees with capacity checks. | Duplicate batch enrollment blocked; max capacity enforced; program-batch-trainer links work. |
| **Phase 5: Training Schedule Management** | `TrainingSession` model; CRUD, reschedule, cancel; trainer & batch overlap conflict detection; daily/weekly/monthly Jinja2 schedule views; trainer session report form. | Overlapping trainer schedule rejected with flash error; daily/weekly/monthly views render accurately. |
| **Phase 6: Attendance Management** | `Attendance` model; bulk session attendance marking (`Present`, `Absent`, `Late`, `Excused`); duplicate prevention; batch/trainee/trainer views; date/batch filters; CSV export. | Duplicate entry prevented; attendance % matches marked records; CSV downloads cleanly. |
| **Phase 7: Performance & Feedback** | `TrainerPerformance` & `Feedback` models; `metrics_service.py` auto-calculations; admin evaluation workflow; feedback submission, ratings & summary pages. | Performance metrics auto-compute from sessions/attendance/feedback; evaluations save & display. |
| **Phase 8: Reports, Analytics & Exports** | `reports` blueprint & templates; all 9 report types with Date/Batch/Trainer/Program filters; CSV export & `@media print` printable views. | All 9 reports render accurate filtered data, export valid CSVs, and format cleanly for print. |
| **Phase 9: Notifications, Audit Logs & UI Polish** | Full `notifications` & `activity_logs` integration across all modules, reminder generation, user management & settings UI, responsive/mobile & empty-state audit. | Notifications trigger on schedule/batch/attendance events; audit logs record mutations; zero broken links/dummy buttons. |
| **Phase 10: Testing, Seed Data & Documentation** | Comprehensive `seed.py` dataset across all 12 tables; automated test suite (`tests/`) covering models, constraints, RBAC, and routes; `README.md` with local & MySQL migration instructions. | Full test suite passes; fresh DB init + seed runs cleanly; app verified end-to-end. |

---

## 9. Coding Standards & Final Deliverables Checklist

### Coding Standards
- Strict **PEP 8** formatting and meaningful docstrings/comments.
- Blueprint-per-domain modularity and Jinja2 template inheritance + reusable macros (`_pagination.html`, `_empty_state.html`, `_delete_modal.html`).
- DRY shared helpers for pagination, CSV generation, upload handling, and audit logging.
- Every database mutation wrapped in explicit `try / except` with `db.session.rollback()` on failure and user-friendly flash feedback.

### Final Deliverables Checklist
- [ ] Complete modular Flask project structure (`trainer_management/`)
- [ ] All 12 SQLAlchemy models with PKs, FKs, unique constraints, indexes, and timestamps
- [ ] All Flask Blueprints, WTForms, and backend RBAC decorators
- [ ] All Jinja2 HTML5 + Bootstrap 5 templates (zero JS frontend frameworks)
- [ ] Custom CSS (`style.css` including CSS charts & `@media print`) and minimal Vanilla JS (`main.js`)
- [ ] Database initialization, Flask-Migrate setup, and rich sample `seed.py`
- [ ] `requirements.txt`, `.env.example`, and `README.md` (local setup & MySQL migration guide)
- [ ] Verified end-to-end test suite with zero TODOs or placeholder buttons
