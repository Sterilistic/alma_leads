# Lead Management System - System Design

## Overview
A lead management system that allows prospects to submit their information through public APIs, with email notifications and internal APIs for attorneys to manage leads.

## Architecture

### Components
1. **FastAPI Backend** - REST API server
2. **PostgreSQL Database** - Data persistence (Docker)
3. **Email Service** - SMTP for notifications
4. **Authentication System** - JWT-based auth for all endpoints
5. **File Storage** - Resume/CV file handling
6. **Rate Limiting** - IP-based rate limiting for all endpoints
7. **Internal APIs** - RESTful APIs for lead management

### Data Flow
```
Prospect > Public API → Database → Email Notifications
Attorney > Internal API → Database (with JWT auth)
```

## Database Schema

### Leads Table
- `id` (UUID, Primary Key)
- `first_name` (String, Required)
- `last_name` (String, Required)
- `email` (String, Required, Unique)
- `resume_path` (String, Required) - File path to uploaded resume
- `state` (Enum: PENDING, REACHED_OUT)
- `created_at` (Timestamp)
- `updated_at` (Timestamp)

### Users Table (for internal auth)
- `id` (UUID, Primary Key)
- `username` (String, Unique)
- `email` (String, Unique)
- `hashed_password` (String)
- `role` (Enum: ATTORNEY, ADMIN)
- `created_at` (Timestamp)

## API Endpoints

### Public Endpoints (No Authentication Required, Rate Limited)
- `POST /api/v1/public/leads` - Create new lead (5 requests/minute)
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

## Security Considerations
- JWT tokens for internal API access only
- Public endpoints require no authentication (as per requirements)
- Rate limiting on all endpoints (IP-based)
- File upload validation for resumes
- Input validation and sanitization
- CORS configuration
- Password hashing with bcrypt
- JWT-based authentication for internal APIs
- Protection against abuse and spam

## Email Notifications
- **Prospect Email**: Confirmation of submission
- **Attorney Email**: New lead notification with details

## File Handling
- Resume files stored in `uploads/` directory
- File type validation (PDF, DOC, DOCX)
- File size limits
- Secure file serving

## Access Points
- **API Documentation**: `http://localhost:8000/docs`
- **PostgreSQL Admin**: `http://localhost:5050`
  - Email: `admin@example.com`
  - Password: `admin123`
- **Database Connection**:
  - Host: `localhost:5432`
  - Database: `lead_management`
  - Username: `user` / Password: `password`

## User Management
- **User Registration**: Via `/api/v1/auth/register` endpoint
- **User Authentication**: Via `/api/v1/auth/login` endpoint (returns JWT token)
- **JWT Tokens**: Required for all internal API access
- **User Roles**: ATTORNEY, ADMIN (extensible for future roles)
- **Password Security**: bcrypt hashing with salt

## API Features
- **Public APIs**: Lead submission (no authentication required)
- **Internal APIs**: Lead management (JWT authentication required)
- **Rate Limiting**: IP-based protection on all endpoints
- **File Upload**: Secure resume/CV handling
- **Email Notifications**: Automatic prospect and attorney notifications

## Setup Process
1. **Start Services**: `docker-compose up -d`
2. **Create Users**: Via API registration endpoint
3. **Access APIs**: Use JWT tokens for internal endpoints
4. **Database Management**: Via pgAdmin at http://localhost:5050

## Docker Setup
- PostgreSQL database in Docker container
- Application can run in Docker or locally
- Database URL: `postgresql://user:password@db:5432/lead_management` (Docker)
- Database URL: `postgresql://user:password@localhost:5432/lead_management` (Local)
- **No setup scripts required** - API-first approach
