# Lead Management System

A comprehensive lead management system built with FastAPI that allows prospects to submit their information through public APIs, with email notifications and internal APIs for attorneys to manage leads.

## Features

- **Public Lead Submission**: Prospects can submit their information including resume/CV
- **Email Notifications**: Automatic emails to both prospects and attorneys
- **Internal APIs**: RESTful APIs for attorneys to manage leads
- **Lead State Management**: Track lead progression from PENDING to REACHED_OUT
- **File Upload**: Secure resume/CV file handling with download links
- **Authentication**: JWT-based authentication for internal APIs
- **Rate Limiting**: IP-based rate limiting on all endpoints

## System Architecture

```
Prospect → Public API → Database → Email Notifications
Attorney → Internal API → Database (with JWT auth)
```

## Tech Stack

- **Backend**: FastAPI
- **Database**: PostgreSQL
- **Authentication**: JWT tokens
- **File Storage**: Local file system
- **Email**: SMTP
- **Migration**: Alembic

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Database Setup

1. Install PostgreSQL
2. Create a database:
   ```sql
   CREATE DATABASE lead_management;
   ```
3. Update the `DATABASE_URL` in your environment variables or `.env` file

### 3. Environment Configuration

Copy `env.example` to `.env` and update the values:

```bash
cp env.example .env
```

Update the following variables:
- `DATABASE_URL`: Your PostgreSQL connection string
- `SECRET_KEY`: A secure secret key for JWT tokens
- `SMTP_USERNAME` and `SMTP_PASSWORD`: Your email credentials

### 4. Database Migration

```bash
# Initialize Alembic (if not already done)
alembic init alembic

# Create and run migrations
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### 5. Run with Docker (Recommended)

```bash
# Start all services
docker-compose up -d

# Access the application:
# - API Documentation: http://localhost:8000/docs
# - PostgreSQL Admin (pgAdmin): http://localhost:5050
#   - Email: admin@example.com
#   - Password: admin123
```

### 6. Run Locally (Alternative)

```bash
# Make sure PostgreSQL is running
# Update .env file with correct DATABASE_URL
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## Database Management

The system includes pgAdmin for database management:

- **URL**: `http://localhost:5050`
- **Login**: `admin@example.com` / `admin123`
- **Database Connection**:
  - Host: `localhost`
  - Port: `5432`
  - Database: `lead_management`
  - Username: `user`
  - Password: `password`

## API Documentation

Once the application is running, you can access:

- **Interactive API docs**: `http://localhost:8000/docs`
- **ReDoc documentation**: `http://localhost:8000/redoc`

## API Endpoints

### Public Endpoints (No Authentication Required, Rate Limited)

- `POST /api/v1/public/leads` - Create a new lead (5 requests/minute)
- `GET /api/v1/public/leads/{lead_id}` - Get lead by ID (30 requests/minute)

### Internal Endpoints (Authentication Required, Rate Limited)

- `GET /api/v1/internal/leads` - List all leads (60 requests/minute)
- `GET /api/v1/internal/leads/{lead_id}` - Get specific lead details (60 requests/minute)
- `PUT /api/v1/internal/leads/{lead_id}/state` - Update lead state (30 requests/minute)
- `DELETE /api/v1/internal/leads/{lead_id}` - Delete lead (20 requests/minute)

### Authentication Endpoints

- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Authenticate user
- `GET /api/v1/auth/me` - Get current user info

## Usage Examples

### 1. Register a User

```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "email": "admin@example.com", "password": "admin123"}'
```

### 2. Authenticate

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

### 3. Create a Lead (Public - No Authentication Required)

```bash
curl -X POST "http://localhost:8000/api/v1/public/leads" \
  -H "Content-Type: multipart/form-data" \
  -F "first_name=John" \
  -F "last_name=Doe" \
  -F "email=john.doe@example.com" \
  -F "resume=@/path/to/resume.pdf"
```

### 4. List Leads (Internal - Requires Authentication)

```bash
curl -X GET "http://localhost:8000/api/v1/internal/leads" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

### 5. Update Lead State (Internal - Requires Authentication)

```bash
curl -X PUT "http://localhost:8000/api/v1/internal/leads/{lead_id}/state" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"state": "REACHED_OUT"}'
```

## Lead States

- **PENDING**: Initial state when lead is created
- **REACHED_OUT**: State when attorney has contacted the prospect

## File Upload

- Supported formats: PDF, DOC, DOCX
- Maximum file size: 10MB
- Files are stored in the `uploads/` directory

## Email Configuration

The system sends two types of emails:

1. **Prospect Confirmation**: Sent to the prospect after submission
2. **Attorney Notification**: Sent to attorneys about new leads

Configure SMTP settings in your `.env` file.

## Security Features

- JWT-based authentication for internal endpoints
- Password hashing with bcrypt
- File upload validation
- Rate limiting on all endpoints (IP-based)
- Input validation and sanitization
- CORS configuration

## Testing

Run tests with pytest:

```bash
pytest tests/
```