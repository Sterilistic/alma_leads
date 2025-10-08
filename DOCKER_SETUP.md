# Docker Setup for Lead Management System

## Quick Start

### Option 1: Full Docker Setup (Recommended)

```bash
# Start all services (API + Database + pgAdmin)
docker-compose up -d

# Access the application:
# - API Documentation: http://localhost:8000/docs
# - PostgreSQL Admin: http://localhost:5050
#   - Email: admin@example.com
#   - Password: admin123
```

### Option 2: Database Only

```bash
# Start only PostgreSQL and pgAdmin
docker-compose up -d db pgadmin

# Run application locally
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Option 3: Manual Setup

1. **Start PostgreSQL Database**
   ```bash
   docker-compose up -d db
   ```

2. **Wait for Database to be Ready**
   ```bash
   # Check if database is ready
   docker-compose exec db pg_isready -U user -d lead_management
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Database Migrations**
   ```bash
   alembic upgrade head
   ```

5. **Run the Application**
   ```bash
   uvicorn app.main:app --reload
   ```

## User Management

The system uses JWT-based authentication. Users are created via the API:

### Create a User
```bash
# Register a new user
curl -X POST "http://localhost:8000/api/v1/auth/register" \
     -H "Content-Type: application/json" \
     -d '{"username": "admin", "email": "admin@example.com", "password": "admin123"}'
```

### Login to Get JWT Token
```bash
# Login to get JWT token
curl -X POST "http://localhost:8000/api/v1/auth/login" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=admin&password=admin123"
```

### Use JWT Token for API Access
```bash
# Use the token from login response
curl -X GET "http://localhost:8000/api/v1/internal/leads" \
     -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

## Database Configuration

The PostgreSQL database is configured with:
- **Host**: localhost
- **Port**: 5432
- **Database**: lead_management
- **Username**: user
- **Password**: password

## pgAdmin Database Management

pgAdmin is included for easy database management:

### Access pgAdmin
- **URL**: http://localhost:5050
- **Email**: `admin@example.com`
- **Password**: `admin123`

### Connect to Database in pgAdmin
1. **Login to pgAdmin** using the credentials above
2. **Add New Server**:
   - **Name**: `Lead Management DB`
   - **Host**: `db` (or `localhost` if connecting from host)
   - **Port**: `5432`
   - **Database**: `lead_management`
   - **Username**: `user`
   - **Password**: `password`

### pgAdmin Features
- **Database Browser**: View tables, schemas, and data
- **Query Tool**: Run SQL queries directly
- **Data Export/Import**: Backup and restore data
- **User Management**: Manage database users and permissions
- **Performance Monitoring**: View database statistics and logs

## Useful Commands

### Database Management

```bash
# View database logs
docker-compose logs db

# Connect to database
docker-compose exec db psql -U user -d lead_management

# Stop database
docker-compose down

# Stop and remove volumes (WARNING: This will delete all data)
docker-compose down -v
```

### Application Management

```bash
# Run the application
python run.py

# Run with auto-reload
uvicorn app.main:app --reload

# Run tests
pytest tests/
```

## Environment Variables

The application uses the following environment variables (configured in `.env`):

```env
DATABASE_URL=postgresql://user:password@localhost:5432/lead_management
SECRET_KEY=your-secret-key-change-in-production
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_USE_TLS=true
```

## Troubleshooting

### Database Connection Issues

1. **Check if PostgreSQL is running:**
   ```bash
   docker-compose ps
   ```

2. **Check database logs:**
   ```bash
   docker-compose logs db
   ```

3. **Restart the database:**
   ```bash
   docker-compose restart db
   ```

### Migration Issues

1. **Reset migrations:**
   ```bash
   # Remove existing migration files
   rm -rf alembic/versions/*.py
   
   # Create new migration
   alembic revision --autogenerate -m "Initial migration"
   
   # Apply migration
   alembic upgrade head
   ```

### Port Conflicts

If port 5432 is already in use:

1. **Check what's using the port:**
   ```bash
   lsof -i :5432
   ```

2. **Stop conflicting services or change the port in docker-compose.yml**

## Production Considerations

For production deployment:

1. **Use strong passwords**
2. **Enable SSL/TLS**
3. **Use environment variables for secrets**
4. **Set up proper backup strategies**
5. **Use a reverse proxy (nginx)**
6. **Enable logging and monitoring**

## API Access

Once the application is running:

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Database**: localhost:5432

## Default Admin User

After running the setup, you can login with:
- **Username**: admin
- **Password**: admin123
