# MedInsight Setup Guide

## Quick Start with Docker

1. **Clone and navigate to the project:**
   ```bash
   cd medinsight_V0
   ```

2. **Create environment file:**
   ```bash
   # Copy the example (or create manually)
   # Note: .env.example might be blocked, so create .env manually
   ```

3. **Generate secure keys:**
   ```python
   # Run this Python script to generate keys:
   python -c "import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(32)); print('ENCRYPTION_KEY=' + secrets.token_urlsafe(32))"
   ```

4. **Create `.env` file in project root:**
   ```env
   SECRET_KEY=<generated-secret-key>
   ENCRYPTION_KEY=<generated-encryption-key>
   DATABASE_URL=postgresql://medinsight:medinsight_password@db:5432/medinsight_db
   DEBUG=true
   CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]
   ```

5. **Start services:**
   ```bash
   docker-compose up -d
   ```

6. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## First User Registration

1. Use the `/api/v1/auth/register` endpoint to create your first user
2. The response will include an MFA QR code - scan it with an authenticator app
3. Use the MFA code when logging in

## Local Development Setup

### Backend

1. **Create virtual environment:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up PostgreSQL:**
   - Install PostgreSQL locally or use Docker
   - Create database: `createdb medinsight_db`
   - Update DATABASE_URL in `.env`

4. **Run migrations (if using Alembic):**
   ```bash
   # For now, tables are created automatically on startup
   # In production, use Alembic for migrations
   ```

5. **Start server:**
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Start development server:**
   ```bash
   npm run dev
   ```

## Database Initialization

The database tables are automatically created on first startup via `Base.metadata.create_all()` in `main.py`.

For production, you should:
1. Set up Alembic for migrations
2. Remove the automatic table creation
3. Run migrations manually

## Troubleshooting

### Port Already in Use
- Change ports in `docker-compose.yml` or stop conflicting services

### Database Connection Issues
- Ensure PostgreSQL is running
- Check DATABASE_URL in `.env`
- Verify database credentials

### File Upload Errors
- Ensure `uploads/` directory exists and is writable
- Check file size limits (30MB default)

### CORS Errors
- Verify CORS_ORIGINS in `.env` includes your frontend URL
- Check that frontend proxy is configured correctly

## Production Deployment

1. **Security:**
   - Use strong, unique SECRET_KEY and ENCRYPTION_KEY
   - Set DEBUG=false
   - Use HTTPS only
   - Configure proper CORS origins
   - Set up firewall rules

2. **Database:**
   - Use managed PostgreSQL service
   - Set up regular backups
   - Configure connection pooling

3. **File Storage:**
   - Consider using S3 or similar for file storage
   - Implement file versioning
   - Set up retention policies

4. **Monitoring:**
   - Set up logging (e.g., ELK stack)
   - Configure health checks
   - Set up error tracking (e.g., Sentry)

5. **Scaling:**
   - Use load balancer
   - Configure horizontal scaling
   - Set up Redis for caching/sessions

