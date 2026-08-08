# Project Overview: Student Management System Backend

This document provides a highly detailed, step-by-step, and file-by-file analysis of the **Student Management Project** backend. The system is built with **FastAPI** (Python), using **SQLAlchemy ORM** for database interaction, **PostgreSQL** for persistence, and **Docker** for containerized deployment.

---

## 1. System Architecture & Directory Structure

The project follows a **Layered Architecture** pattern (often termed Onion Architecture), separating concerns into discrete modules:
- **Routes / API Layer (`app/api/`)**: Defines the HTTP endpoints, handles request validation, and returns responses.
- **Service Layer (`app/services/`)**: Contains business logic (though currently, some API routes execute queries directly).
- **Data Models (`app/models/`)**: Defines SQLAlchemy ORM database models.
- **Schemas (`app/schemas/`)**: Defines Pydantic data validation schemas for requests and responses.
- **Utilities (`app/utils/`)**: General helper functions, security (hashing, JWT), permission checking, and exception handling.

### Workspace Directory Tree
```text
Student-Management-Project/
│
├── docker-compose.yml           # Configures PostgreSQL and FastAPI services
└── Backend/                     # Backend Application Root
    ├── Dockerfile               # Python containerization setup
    ├── requirements.txt         # Project dependencies
    ├── README.md                # Project documentation (empty)
    └── app/                     # Source Directory
        ├── main.py              # Application entrypoint
        ├── database.py          # SQLAlchemy engine & session lifecycle setup
        ├── config.py            # Configuration settings via Pydantic
        │
        ├── api/                 # Endpoint routers & dependencies
        │   ├── __init__.py      # Exports routers
        │   ├── deps.py          # Dependency injection (db sessions, JWT validation)
        │   ├── auth.py          # Authentication (login & registration)
        │   ├── users.py         # User management
        │   ├── students.py      # Student CRUD operations
        │   ├── teachers.py      # Teacher CRUD operations
        │   ├── courses.py       # Course management
        │   ├── attendance.py    # Attendance tracking
        │   ├── grades.py        # Grade submission & retrieval
        │   └── timetable.py     # Timetable scheduling
        │
        ├── models/              # Database models (declarative tables)
        │   ├── __init__.py      # Package exports & relationship registry
        │   ├── user.py          # User table with role definition
        │   ├── student.py       # Student table (1-to-1 with User, M-to-M with Course)
        │   ├── teacher.py       # Teacher table (1-to-1 with User, 1-to-M with Course)
        │   ├── course.py        # Course table
        │   ├── attendance.py    # Attendance table (linked to Student & Course)
        │   ├── grade.py         # Grade table (linked to Student & Course)
        │   └── timetable.py     # Timetable table (linked to Course & Teacher)
        │
        ├── schemas/             # Pydantic schemas (Data Transfer Objects)
        │   ├── __init__.py      # Exports schemas
        │   ├── user.py          # User request/response schemas
        │   ├── student.py       # Student request/response schemas
        │   ├── teacher.py       # Teacher request/response schemas
        │   ├── course.py        # Course request/response schemas
        │   ├── attendance.py    # Attendance request/response schemas
        │   ├── grade.py         # Grade request/response schemas
        │   └── timetable.py     # Timetable request/response schemas
        │
        ├── services/            # Business Logic Layer (Encapsulated operations)
        │   ├── __init__.py      # Service exports
        │   ├── auth_service.py  # Registration & Token Generation logic
        │   ├── user_service.py  # User fetching logic
        │   ├── student_service.py# Student CRUD operations logic
        │   ├── teacher_service.py# Teacher CRUD operations logic
        │   ├── course_service.py # Course management logic
        │   ├── attendance_service.py # Attendance tracking logic
        │   ├── grade_service.py  # Grade processing logic
        │   └── timetable_service.py# Timetable scheduling logic
        │
        └── utils/               # Utilities & Helpers
            ├── __init__.py      # Package exports
            ├── exceptions.py    # Custom exception classes & handlers
            ├── helpers.py       # Pagination, formatting, dictionary helpers
            ├── permissions.py   # Decorators for role-based access control
            └── security.py      # Password hashing (bcrypt) & JWT operations
```

---

## 2. Database Schema (Entity Relationship Diagram)

The following Mermaid diagram maps the database tables, fields, types, and constraints:

```mermaid
erDiagram
    USER {
        int id PK
        string username UNIQUE
        string name
        string email UNIQUE
        string password_hash
        RoleEnum role "Admin, Teacher, Student, Parent"
        datetime created_at
        datetime updated_at
    }

    STUDENT {
        int id PK
        int user_id FK "1-to-1 with User"
        string admission_no UNIQUE
        date date_of_birth
        string gender
        string address
        string guardian_name
        string guardian_contact
        datetime enrollment_date
        datetime created_at
        datetime updated_at
    }

    TEACHER {
        int id PK
        int user_id FK "1-to-1 with User"
        string employee_id UNIQUE
        date hire_date
        string subjects
        string bio
        datetime created_at
        datetime updated_at
    }

    COURSE {
        int id PK
        string code UNIQUE
        string title
        text description
        int credits
        int teacher_id FK "SET NULL"
        datetime created_at
        datetime updated_at
    }

    COURSE_STUDENTS {
        int course_id PK, FK
        int student_id PK, FK
    }

    ATTENDANCE {
        int id PK
        int student_id FK
        int course_id FK
        date date
        AttendanceStatus status "P, A, L, E"
        string remark
        datetime recorded_at
    }

    GRADE {
        int id PK
        int student_id FK
        int course_id FK
        float score
        GradeScale grade "A, B, C, D, F"
        string term
        string remark
        datetime awarded_at
    }

    TIMETABLE {
        int id PK
        int course_id FK
        int teacher_id FK
        DayOfWeek day "monday to saturday"
        time start_time
        time end_time
        string classroom
        datetime created_at
        datetime updated_at
    }

    USER ||--o| STUDENT : "has student profile"
    USER ||--o| TEACHER : "has teacher profile"
    TEACHER ||--o{ COURSE : "teaches"
    COURSE }|--o{ COURSE_STUDENTS : "has association"
    STUDENT }|--o{ COURSE_STUDENTS : "enrolled in"
    STUDENT ||--o{ ATTENDANCE : "has records"
    COURSE ||--o{ ATTENDANCE : "monitors"
    STUDENT ||--o{ GRADE : "receives"
    COURSE ||--o{ GRADE : "graduated in"
    COURSE ||--o{ TIMETABLE : "scheduled in"
    TEACHER ||--o{ TIMETABLE : "assigned to"
```

---

## 3. Data Flow Diagram

When an HTTP request is received, it follows a structured pathway through the system layers:

```mermaid
graph TD
    Client[Client Browser/API Client] -->|HTTP Request + JWT| FastAPI[FastAPI App: main.py]
    FastAPI -->|Check Credentials / JWT| Deps[Dependencies: deps.py]
    Deps -->|Verify Role / Permissions| Security[Security: security.py & permissions.py]
    Security -->|Load Current User| UserDB[(Database: User Table)]
    Deps -->|Inject Database Session| Route[Router: app/api/*.py]
    Route -->|Execute Business Queries| DB[(Database: PostgreSQL)]
    Route -->|Serialize/Validate Response| Schemas[Schemas: app/schemas/*.py]
    Schemas -->|JSON Response| Client
```

---

## 4. File-by-File Breakdown

Let's examine every single file in the project, explaining its contents and design.

### A. Root Configurations

#### 1. [`docker-compose.yml`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/docker-compose.yml)
- **Purpose**: Defines a multi-container Docker application.
- **Details**:
  - `postgres` service: Runs a PostgreSQL 16 container, exposes it on port `5433` (forwarded to container port `5432`), configures default login credentials, and mounts a persistent volume `postgres_data`.
  - `fastapi` service: Builds the application container using `Backend/Dockerfile`, sets `postgres-db` as a dependency, sets environment variable `DATABASE_URL` pointing to the database container, exposes port `8000`, and binds mounts `./Backend` to enable local reload during development.

#### 2. [`Backend/Dockerfile`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/Dockerfile)
- **Purpose**: Containerizes the FastAPI application.
- **Details**:
  - Uses the official `python:3.9-slim` base image.
  - Installs system libraries needed for building database drivers (`psycopg2`): `build-essential` and `libpq-dev`.
  - Copies `requirements.txt` first to cache package installation layers.
  - Installs dependencies using `pip`.
  - Copies the backend codebase, sets the `PYTHONPATH` to `/app` (allowing absolute imports of `Backend.app`), and exposes port `8000`.
  - Runs the FastAPI application with Uvicorn: `uvicorn Backend.app.main:app --host 0.0.0.0 --port 8000 --reload`.

#### 3. [`Backend/requirements.txt`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/requirements.txt)
- **Purpose**: Specifies backend libraries.
- **Dependencies listed**:
  - `fastapi` / `uvicorn`: Web framework and server.
  - `sqlalchemy` / `psycopg2`: Database ORM and PostgreSQL driver.
  - `pydantic_settings` / `pydantic[email]`: Configuration parsing and schema validators.
  - `Alembic`: Migration support (not currently configured/used).
  - `python-jose[cryptography]`: JWT generation/decoding.
  - `passlib`: Password hashing.
  - `python-multipart`: Handling file uploads / form data.

---

### B. Core Application Configuration

#### 4. [`Backend/app/main.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/main.py)
- **Purpose**: Sets up the FastAPI application, mounts middlewares, and registers routers.
- **Key Operations**:
  - Initializes FastAPI with title `"School Management API"`.
  - Creates all database tables automatically on startup via `Base.metadata.create_all(bind=engine)`.
  - Attaches `CORSMiddleware` configured to allow wildcard Origins (`*`), Credentials, Methods, and Headers.
  - Includes routers for `auth`, `users`, `students`, `teachers`, `courses`, `attendance`, `grades`, and `timetable` with prefixes and descriptive OpenAPI tags.

#### 5. [`Backend/app/database.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/database.py)
- **Purpose**: Manages database engine and sessions.
- **Key Operations**:
  - Parses `DATABASE_URL` from environment variables, defaulting to `postgresql://postgres:postgres@localhost:5432/school_management_db`.
  - Configures the SQLAlchemy `engine` and generates `SessionLocal` with disabled auto-commit and auto-flush.
  - Declares the `Base` class for declarative database models.
  - Exposes `get_db()`: a generator function providing a database session context that is guaranteed to close once the request finishes.

#### 6. [`Backend/app/config.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/config.py)
- **Purpose**: Load configuration variables using Pydantic Settings.
- **Details**:
  - Loads env vars from a `.env` file.
  - Defines `Settings` schema covering DB coordinates (`POSTGRES_USER`, `POSTGRES_PASSWORD`, etc.), the constructed `DATABASE_URL`, authentication parameters (`JWT_SECRET`, `JWT_ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`, `REFRESH_TOKEN_EXPIRE_DAYS`), and `DEBUG` mode status.
  - Exports a singleton instance `settings`.

---

### C. Models Layer (`Backend/app/models/`)

#### 7. [`models/__init__.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/models/__init__.py)
- **Purpose**: Consolidates model imports so SQLAlchemy registers all tables under `Base.metadata`.

#### 8. [`models/user.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/models/user.py)
- **Purpose**: Represents registered system users.
- **Details**:
  - Declares `RoleEnum` with roles: `Admin`, `Teacher`, `Student`, and `Parent`.
  - `User` table properties: `id`, `username` (unique), `name`, `email` (unique), `password_hash`, `role`, and timestamps (`created_at`, `updated_at`).
  - Defines 1-to-1 relationships to `student` and `teacher` models using `uselist=False`.

#### 9. [`models/student.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/models/student.py)
- **Purpose**: Represents student-specific metadata.
- **Details**:
  - Declares `Student` model linked to `User` via foreign key `user_id` (ondelete cascading).
  - Tracks `admission_no`, `date_of_birth`, `gender`, `address`, and guardian information.
  - Defines relationships:
    - `user`: back-populates to user profile.
    - `courses`: many-to-many link to `Course` through the `course_students` association table.
    - `attendances` & `grades`: cascading relationships that delete matching records if the student is deleted.

#### 10. [`models/teacher.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/models/teacher.py)
- **Purpose**: Represents teacher-specific metadata.
- **Details**:
  - Declares `Teacher` model linked to `User` via foreign key `user_id` (ondelete cascading).
  - Tracks `employee_id`, `hire_date`, `subjects` (stringified list), and `bio`.
  - Establishes relationships to `user`, `courses` (1-to-Many), and `timetables`.

#### 11. [`models/course.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/models/course.py)
- **Purpose**: Represents academic courses.
- **Details**:
  - Declares the many-to-many helper association table `course_students` mapping `course_id` and `student_id`.
  - `Course` fields: `code` (unique), `title`, `description`, `credits`, and `teacher_id` (foreign key to `teachers.id`, set to null on delete).
  - Relationships: `teacher` (assigned teacher), `students` (enrolled students), `attendances`, `grades`, and `timetables`.

#### 12. [`models/attendance.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/models/attendance.py)
- **Purpose**: Logs daily attendance.
- **Details**:
  - Defines `AttendanceStatus` enum: `P` (Present), `A` (Absent), `L` (Late), `E` (Excused).
  - Adds a `UniqueConstraint` on `(student_id, course_id, date)` to ensure a student cannot have double attendance records on the same day for a course.
  - Tracks `student_id`, `course_id`, `date`, `status`, `remark`, and creation time.

#### 13. [`models/grade.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/models/grade.py)
- **Purpose**: Tracks student marks.
- **Details**:
  - Defines `GradeScale` enum: `A`, `B`, `C`, `D`, `F`.
  - Tracks `student_id`, `course_id`, `score` (numeric, e.g. 92.5), `grade` enum, `term` (e.g., "Term 1"), and `remark`.

#### 14. [`models/timetable.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/models/timetable.py)
- **Purpose**: Defines course scheduling.
- **Details**:
  - Defines `DayOfWeek` enum: `monday` to `saturday`.
  - Fields: `course_id`, `teacher_id`, `day` enum, `start_time`, `end_time`, and `classroom`.

---

### D. Schemas Layer (`Backend/app/schemas/`)

Pydantic schemas serialize inputs/outputs and enforce API request validation.

- **[`schemas/__init__.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/schemas/__init__.py)**: Bundles exports.
- **[`schemas/user.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/schemas/user.py)**: Defines `UserBase`, `UserCreate` (with password), `UserUpdate`, `UserRead` (returning ID and credentials with Pydantic V2 `from_attributes = True`), and `UserDelete`.
- **[`schemas/student.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/schemas/student.py)**: Configures `StudentBase`, `StudentCreate`, `StudentUpdate`, and `StudentOut` (which embeds user credentials and courses list).
- **[`schemas/teacher.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/schemas/teacher.py)**: Configures `TeacherBase`, `TeacherCreate`, `TeacherUpdate`, and `TeacherOut` (embedding user metadata and courses).
- **[`schemas/course.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/schemas/course.py)**: Defines structures for creating, updating, and deleting/reading courses (`CourseDelete`).
- **[`schemas/attendance.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/schemas/attendance.py)**: Validates attendance creation (`AttendanceCreate`), updates (`AttendanceUpdate`), and responses (`AttendanceOut`).
- **[`schemas/grade.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/schemas/grade.py)**: Validates input/output structure for marks.
- **[`schemas/timetable.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/schemas/timetable.py)**: Validates timetable day/time ranges and classrooms.

---

### E. Utilities Layer (`Backend/app/utils/`)

#### 15. [`utils/exceptions.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/utils/exceptions.py)
- **Purpose**: Implements custom exception handlers.
- **Details**:
  - Declares `AppException(Exception)` capturing custom messages and HTTP status codes.
  - Registers exception handlers with FastAPI to format responses into consistent JSON objects containing `"error"` and `"path"` attributes.

#### 16. [`utils/permissions.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/utils/permissions.py)
- **Purpose**: Implements decorator-based security.
- **Details**:
  - Exposes `@role_required([RoleEnum])` as a decorator that checks the injected user's role against permitted roles. If unauthorized, it raises an HTTP 403 Forbidden.

#### 17. [`utils/security.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/utils/security.py)
- **Purpose**: Core cryptography module.
- **Details**:
  - Instantiates `CryptContext` using `bcrypt` for password hashing.
  - `hash_password(password)`: Hashes plaintext passwords.
  - `verify_password(plain, hashed)`: Compares inputs against stored hashes.
  - `create_access_token(data, expires_delta)`: Encodes values into a JWT signature utilizing settings.
  - `decode_token(token)`: Validates JWT signature and expiry.

#### 18. [`utils/helpers.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/utils/helpers.py)
- **Purpose**: Formatting and utility helpers.
- **Details**:
  - `paginate()`: Utility to slice array results based on page number and page size.
  - `format_name()`: Capitalizes names.
  - `to_dict()`: Convers SQLAlchemy database models to raw key-value dictionaries.

---

### F. API Routing Layer (`Backend/app/api/`)

The API layer is responsible for defining endpoints.

#### 19. [`api/deps.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/api/deps.py)
- **Purpose**: Establishes route dependencies.
- **Details**:
  - Instantiates `OAuth2PasswordBearer` to extract bearer tokens from request headers.
  - `get_current_user()`: Decodes the JWT bearer token, checks the username, fetches the user from the database, and returns the DB model. Raises 401 Unauthorized if verification fails.
  - `require_role(required_roles)`: A dependency that checks if the fetched user has the correct role.
  - `require_admin()`: Helper dependency enforcing the `Admin` role.

#### 20. [`api/auth.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/api/auth.py)
- **Endpoints**:
  - `POST /auth/register`: Takes a `UserCreate` schema, checks if email/username already exist, hashes the password, and creates a user.
  - `POST /auth/login`: Accepts credentials (via `OAuth2PasswordRequestForm`), verifies credentials, and generates a JWT.

#### 21. [`api/users.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/api/users.py)
- **Endpoints** (restricted to `Admin`):
  - `GET /users/`: Lists all users.
  - `GET /users/{user_id}`: Retrieves details of a specific user.

#### 22. [`api/students.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/api/students.py)
- **Endpoints**:
  - `POST /` (Admin only): Registers student metadata.
  - `GET /` (Admin/Teacher): Lists all students.
  - `GET /{student_id}` (Admin/Teacher/Student): Retrieves specific student details.
  - `PUT /{student_id}` (Admin only): Updates student metadata.
  - `DELETE /{student_id}` (Admin only): Deletes student records.

#### 23. [`api/teachers.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/api/teachers.py)
- **Endpoints**:
  - `POST /` (Admin only): Creates teacher metadata.
  - `GET /` (Admin/Teacher): Lists all teachers.

#### 24. [`api/courses.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/api/courses.py)
- **Endpoints**:
  - `POST /` (Admin/Teacher): Creates a new course.
  - `GET /` (Public/All): Lists all courses.
  - `GET /{course_id}` (Public/All): Gets details of a specific course.
  - `PUT /{course_id}` (Admin/Teacher): Updates course details.

#### 25. [`api/attendance.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/api/attendance.py)
- **Endpoints**:
  - `POST /` (Admin/Teacher): Marks attendance for a student in a course.
  - `GET /course/{course_id}` (Admin/Teacher): Lists attendance records for a specific course.

#### 26. [`api/grades.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/api/grades.py)
- **Endpoints**:
  - `POST /` (Admin/Teacher): Submits a grade for a student.
  - `GET /student/{student_id}` (Public/All): Retrieves all grades for a student.
  - `PUT /{grade_id}` (Admin/Teacher): Modifies a grade record.

#### 27. [`api/timetable.py`](file:///c:/Users/Abhishek/OneDrive/Documents/BrainerHub/Student-Management-Project/Backend/app/api/timetable.py)
- **Endpoints**:
  - `POST /` (Admin/Teacher): Schedules a timetable entry.
  - `GET /course/{course_id}` (Public/All): Fetches scheduling for a course.
  - `PUT /{timetable_id}` (Admin/Teacher): Modifies a schedule.

---

### G. Services Layer (`Backend/app/services/`)

The services layer is designed to encapsulate logic in static methods (e.g. `StudentService.create_student`, `CourseService.update_course`, etc.) to keep route handlers lean. 

> [!NOTE]
> **Important Architectural Observations:**
> Although files exist for `attendance_service.py`, `auth_service.py`, `course_service.py`, `grade_service.py`, `student_service.py`, `teacher_service.py`, `timetable_service.py`, and `user_service.py`, they are **currently bypassed** by the routes in `app/api/`. 
>
> The API handlers currently execute queries directly via the injected `Session` database parameters instead of calling the service layers. Standardizing the API routes to call these service files would clean up query logic in the controller layer.

---

## 5. Summary of API Endpoints & Access Control

| Route Category | HTTP Method | Path | Allowed Roles | Description |
| :--- | :---: | :--- | :--- | :--- |
| **Auth** | `POST` | `/auth/register` | Open (Public) | Registers a new user |
| | `POST` | `/auth/login` | Open (Public) | Validates credentials and returns JWT token |
| **Users** | `GET` | `/users/` | `Admin` | Lists all users |
| | `GET` | `/users/{user_id}` | `Admin` | Fetches single user detail |
| **Students** | `POST` | `/students/` | `Admin` | Registers a student |
| | `GET` | `/students/` | `Admin`, `Teacher` | Lists all students |
| | `GET` | `/students/{student_id}`| `Admin`, `Teacher`, `Student` | Fetches student metadata |
| | `PUT` | `/students/{student_id}`| `Admin` | Modifies student metadata |
| | `DELETE`| `/students/{student_id}`| `Admin` | Deletes a student |
| **Teachers** | `POST` | `/teachers/` | `Admin` | Registers a teacher |
| | `GET` | `/teachers/` | `Admin`, `Teacher` | Lists all teachers |
| **Courses** | `POST` | `/courses/` | `Admin`, `Teacher` | Creates a course |
| | `GET` | `/courses/` | Open (Public) | Lists all courses |
| | `GET` | `/courses/{course_id}` | Open (Public) | Gets details of a course |
| | `PUT` | `/courses/{course_id}` | `Admin`, `Teacher` | Updates course info |
| **Attendance**| `POST` | `/attendance/` | `Admin`, `Teacher` | Marks attendance record |
| | `GET` | `/attendance/course/{course_id}` | `Admin`, `Teacher` | Lists attendance for course |
| **Grades** | `POST` | `/grades/` | `Admin`, `Teacher` | Awards a student grade |
| | `GET` | `/grades/student/{student_id}` | Open (Public) | Gets student grades |
| | `PUT` | `/grades/{grade_id}` | `Admin`, `Teacher` | Modifies grade record |
| **Timetable** | `POST` | `/timetable/` | `Admin`, `Teacher` | Schedules a timetable entry |
| | `GET` | `/timetable/course/{course_id}` | Open (Public) | Gets timetable for a course |
| | `PUT` | `/timetable/{timetable_id}` | `Admin`, `Teacher` | Modifies timetable entry |
