# Patient Records FastAPI

A comprehensive FastAPI-based patient records management system that enables secure health data management, appointment scheduling, and medical record tracking for patients, doctors, and administrators.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Database Schema](#database-schema)
- [Authentication](#authentication)
- [Environment Variables](#environment-variables)
- [Development](#development)
- [Contributing](#contributing)

## Features

### Core Functionality

- **User Management**: Registration and authentication for patients, doctors, and administrators
- **Patient Profiles**: Manage patient information including contact details, address, and blood group
- **Medical Records**: Doctors can add, view, and manage patient medical records with diagnosis and prescriptions
- **Appointment System**: Schedule and manage appointments between patients and doctors
- **Notification System**: Real-time notifications for users regarding appointments and medical updates
- **JWT-based Authentication**: Secure token-based authentication with role-based access control

### Security Features

- Password hashing with industry-standard algorithms
- JWT token-based authorization
- Role-based access control (RBAC) for different user types
- Protected endpoints with user verification

### User Roles

- **Patient**: Can create profiles, view their records, and book appointments
- **Doctor**: Can add medical records, manage appointments, and view patient information
- **Admin**: Full access to system management (extensible)

## Project Structure

```
patient_records_fastapi/
├── README.md                      # Project documentation
├── app/
│   ├── __init__.py               # App package initialization
│   ├── main.py                   # FastAPI application entry point
│   ├── config.py                 # Configuration and environment settings
│   ├── database.py               # SQLAlchemy setup and database configuration
│   ├── email.py                  # Email notification utilities (placeholder)
│   ├── models/                   # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── user.py              # User model (patients, doctors, admins)
│   │   ├── patient.py           # Patient profile model
│   │   ├── record.py            # Medical record model
│   │   ├── appointment.py       # Appointment model
│   │   └── notification.py      # Notification model
│   ├── routes/                   # API route handlers
│   │   ├── user.py              # Authentication endpoints (register, login)
│   │   ├── patients.py          # Patient profile endpoints
│   │   ├── records.py           # Medical record endpoints
│   │   ├── appointments.py      # Appointment management endpoints
│   │   └── notifications.py     # Notification endpoints
│   ├── schemas/                  # Pydantic validation schemas
│   │   ├── __init__.py
│   │   ├── user.py              # User schemas (registration, login, tokens)
│   │   ├── patient.py           # Patient profile schemas
│   │   ├── record.py            # Medical record schemas
│   │   ├── appointment.py       # Appointment schemas
│   │   └── notification.py      # Notification schemas
│   └── utils/                    # Utility functions
│       └── jwt_handler.py       # JWT token creation and verification
```

## Requirements

- Python 3.8+
- FastAPI
- SQLAlchemy
- Pydantic
- Pydantic-settings
- SQLite (or any SQLAlchemy-compatible database)
- PyJWT
- Passlib (for password hashing)

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd patient_records_fastapi
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install fastapi uvicorn sqlalchemy pydantic pydantic-settings pyjwt passlib python-multipart
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory with the following variables:

```
SQLALCHEMY_DATABASE_URI=sqlite:///./patient_records.db
SECRET_KEY=your-secret-key-here-change-this-in-production
ALGORITHM=HS256
PROJECT_NAME=Patient Records FastAPI
```

## Configuration

### Database Configuration

The application uses SQLAlchemy as the ORM. By default, it's configured to use SQLite, but you can modify the `SQLALCHEMY_DATABASE_URI` in your `.env` file to use other databases:

**PostgreSQL Example:**

```
SQLALCHEMY_DATABASE_URI=postgresql://user:password@localhost:5432/patient_records
```

**MySQL Example:**

```
SQLALCHEMY_DATABASE_URI=mysql+pymysql://user:password@localhost:3306/patient_records
```

### Security Configuration

- Update `SECRET_KEY` in `.env` with a strong, random value for production
- The `ALGORITHM` field specifies the JWT signing algorithm (default: HS256)
- Passwords are hashed using Passlib's bcrypt implementation

## Usage

### Running the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Interactive API Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Authentication (`/auth`)

#### Register User

```
POST /auth/register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepassword123",
  "role": "patient"
}

Response:
{
  "message": "User registered successfully"
}
```

#### Login

```
POST /auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepassword123"
}

Response:
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Patient Profiles (`/patients`)

#### Create Patient Profile

```
POST /patients/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "phone": "+1234567890",
  "address": "123 Main St, City, State",
  "blood_group": "O+"
}

Response:
{
  "id": 1,
  "user_id": 1,
  "phone": "+1234567890",
  "address": "123 Main St, City, State",
  "blood_group": "O+"
}
```

#### Get My Profile

```
GET /patients/me
Authorization: Bearer {access_token}

Response:
{
  "id": 1,
  "user_id": 1,
  "phone": "+1234567890",
  "address": "123 Main St, City, State",
  "blood_group": "O+"
}
```

### Medical Records (`/records`)

#### Add Medical Record

```
POST /records/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "patient_id": 1,
  "diagnosis": "Hypertension",
  "prescription": "Lisinopril 10mg daily"
}

Response:
{
  "message": "Medical record added"
}
```

#### Get Patient Records

```
GET /records/patient/{patient_id}
Authorization: Bearer {access_token}

Response:
[
  {
    "id": 1,
    "patient_id": 1,
    "diagnosis": "Hypertension",
    "prescription": "Lisinopril 10mg daily"
  }
]
```

### Appointments (`/appointments`)

#### Book Appointment

```
POST /appointments/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "patient_id": 1,
  "doctor_id": 2,
  "date": "2024-02-15T10:30:00",
  "status": "pending"
}

Response:
{
  "id": 1,
  "patient_id": 1,
  "doctor_id": 2,
  "date": "2024-02-15T10:30:00",
  "status": "pending"
}
```

#### List Appointments

```
GET /appointments/
Authorization: Bearer {access_token}

Response:
[
  {
    "id": 1,
    "patient_id": 1,
    "doctor_id": 2,
    "date": "2024-02-15T10:30:00",
    "status": "pending"
  }
]
```

### Notifications (`/notifications`)

#### Get My Notifications

```
GET /notifications/
Authorization: Bearer {access_token}

Response:
[
  {
    "id": 1,
    "user_id": 1,
    "title": "Appointment Confirmed",
    "message": "Your appointment is confirmed for Feb 15",
    "is_read": false
  }
]
```

#### Mark Notification as Read

```
PUT /notifications/{notification_id}/read
Authorization: Bearer {access_token}

Response:
{
  "message": "Notification marked as read"
}
```

## Database Schema

### Users Table

```sql
CREATE TABLE users (
  id INTEGER PRIMARY KEY,
  username VARCHAR,
  email VARCHAR UNIQUE,
  password VARCHAR,
  role VARCHAR
);
```

### Patients Table

```sql
CREATE TABLE patients (
  id INTEGER PRIMARY KEY,
  user_id INTEGER FOREIGN KEY,
  phone VARCHAR,
  address VARCHAR,
  blood_group VARCHAR
);
```

### Medical Records Table

```sql
CREATE TABLE medical_records (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER FOREIGN KEY,
  diagnosis VARCHAR,
  prescription VARCHAR
);
```

### Appointments Table

```sql
CREATE TABLE appointments (
  id INTEGER PRIMARY KEY,
  patient_id INTEGER FOREIGN KEY,
  doctor_id INTEGER FOREIGN KEY,
  date DATETIME,
  status VARCHAR
);
```

### Notifications Table

```sql
CREATE TABLE notifications (
  id INTEGER PRIMARY KEY,
  user_id INTEGER FOREIGN KEY,
  title VARCHAR,
  message VARCHAR,
  is_read BOOLEAN
);
```

## Authentication

The application uses JWT (JSON Web Tokens) for authentication:

1. **Registration**: Users create an account with username, email, password, and role
2. **Login**: Users provide email and password to receive an access token
3. **Protected Routes**: Include the token in the Authorization header: `Authorization: Bearer {token}`
4. **Token Verification**: The `get_current_user` dependency verifies tokens and extracts user information

### Token Structure

- **Algorithm**: HS256 (HMAC with SHA-256)
- **Secret Key**: Configured in environment variables
- **Payload**: Contains user email (`sub` claim) and can be extended

## Environment Variables

Create a `.env` file with the following variables:

| Variable                  | Description                | Example                                |
| ------------------------- | -------------------------- | -------------------------------------- |
| `SQLALCHEMY_DATABASE_URI` | Database connection string | `sqlite:///./patient_records.db`       |
| `SECRET_KEY`              | Secret key for JWT signing | `your-secret-key-change-in-production` |
| `ALGORITHM`               | JWT signing algorithm      | `HS256`                                |
| `PROJECT_NAME`            | Application name           | `Patient Records FastAPI`              |

## Development

### Running Tests

```bash
# Create a test file and run with pytest
pytest tests/
```

### Code Structure Guidelines

- Models: Database ORM definitions in `models/`
- Schemas: Pydantic validation schemas in `schemas/`
- Routes: API endpoint handlers in `routes/`
- Utils: Helper functions in `utils/`

### Adding New Endpoints

1. Define a Pydantic schema in `schemas/`
2. Create a SQLAlchemy model in `models/`
3. Add route handlers in `routes/`
4. Include the router in `main.py`

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Future Enhancements

- Email notifications integration
- Appointment reminders
- Prescription management system
- Patient medical history analytics
- Document upload and storage for medical records
- Advanced reporting and statistics
- Real-time notification system with WebSockets
- Multi-factor authentication
- Audit logging
- Data export functionality

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or suggestions, please create an issue in the repository or contact the development team.

---

**Last Updated**: January 2026
