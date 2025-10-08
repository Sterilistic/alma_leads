## Quick Start

### Option 1: Docker Deployment (Recommended)

1. **Start All Services**
   ```bash
   docker-compose up -d
   ```

2. **Access the Application**
   - **API Documentation**: http://localhost:8000/docs
   - **PostgreSQL Admin**: http://localhost:5050
     - Email: `admin@example.com`
     - Password: `admin123`

3. **Database Connection**
   - Host: `localhost:5432`
   - Database: `lead_management`
   - Username: `user` / Password: `password`

4. **pgAdmin Database Management**
   - **URL**: http://localhost:5050
   - **Login**: `admin@example.com` / `admin123`
   - **Features**: Database browser, query tool, data export/import

### Option 2: Local Development

1. **Setup Environment**
   ```bash
   pip install -r requirements.txt
   ```

2. **Update Configuration**
   - Edit `.env` file with your settings
   - Configure database URL
   - Set up email credentials

3. **Run Application**
   ```bash
   uvicorn app.main:app --reload
   ```

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:password@localhost/lead_management` |
| `SECRET_KEY` | JWT secret key | `your-secret-key-change-in-production` |
| `SMTP_HOST` | SMTP server host | `smtp.gmail.com` |
| `SMTP_PORT` | SMTP server port | `587` |
| `SMTP_USERNAME` | Email username | - |
| `SMTP_PASSWORD` | Email password | - |
| `SMTP_USE_TLS` | Use TLS for SMTP | `true` |
| `DEBUG` | Debug mode | `true` |

### Database Setup

1. **PostgreSQL Installation**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install postgresql postgresql-contrib
   
   # macOS
   brew install postgresql
   ```

2. **Create Database**
   ```sql
   CREATE DATABASE lead_management;
   CREATE USER user WITH PASSWORD 'password';
   GRANT ALL PRIVILEGES ON DATABASE lead_management TO user;
   ```

3. **Run Migrations**
   ```bash
   alembic upgrade head
   ```

## Production Deployment

### 1. Security Checklist

- [ ] Change default `SECRET_KEY`
- [ ] Use strong database passwords
- [ ] Configure proper CORS settings
- [ ] Set up HTTPS/SSL
- [ ] Use environment variables for secrets
- [ ] Disable debug mode

### 2. Database Configuration

```bash
# Production database URL example
DATABASE_URL=postgresql://username:password@host:port/database_name
```

### 3. Email Configuration

For Gmail:
1. Enable 2-factor authentication
2. Generate app-specific password
3. Use app password in `SMTP_PASSWORD`

### Health Checks

- **Application**: `GET /health`
- **Database**: Check connection in startup
- **Email**: Test SMTP connection

### Logging

Configure logging in production:
```python
import logging
logging.basicConfig(level=logging.INFO)
```

## Troubleshooting

### Common Issues

1. **Database Connection Failed**
   - Check database URL
   - Verify database is running
   - Check firewall settings

2. **Email Not Sending**
   - Verify SMTP credentials
   - Check firewall (port 587/465)
   - Test with email client

3. **File Upload Issues**
   - Check uploads directory permissions
   - Verify file size limits
   - Check disk space

### Debug Mode

Enable debug logging:
```bash
export DEBUG=true
python run.py
```

## API Testing

```bash
# Test health endpoint
curl http://localhost:8000/health

# Create a lead
curl -X POST "http://localhost:8000/api/v1/leads" \
  -F "first_name=John" \
  -F "last_name=Doe" \
  -F "email=john@example.com" \
  -F "resume=@resume.pdf"

# Login
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -d "username=admin&password=admin123"

# List leads (with token)
curl -H "Authorization: Bearer YOUR_TOKEN" \
  "http://localhost:8000/api/v1/internal/leads"
```
