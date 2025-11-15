# MedInsight - Clinical Decision Support System

MedInsight is a secure, AI-augmented clinical decision support web application that transforms raw medical reports into structured, visual insights for physicians.

## Features

- 🔐 **Secure Authentication**: JWT-based auth with MFA support
- 📄 **Report Upload**: Support for PDF, HL7, TXT, DOCX, JSON, XML formats
- 🤖 **AI-Powered Insights**: Automated analysis with explainable AI
- 📊 **Data Visualization**: Interactive charts for lab trends and comparisons
- 🏥 **HIPAA/GDPR Compliant**: Enterprise-grade security and privacy
- 📱 **Mobile-First**: Responsive design for all devices

## Tech Stack

### Backend
- FastAPI (Python)
- PostgreSQL
- SQLAlchemy ORM
- JWT Authentication
- AES-256 Encryption

### Frontend
- React 18
- Vite
- Tailwind CSS
- Recharts
- React Router

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for local frontend development)
- Python 3.11+ (for local backend development)

### Using Docker Compose (Recommended)

1. Clone the repository:
```bash
git clone <repository-url>
cd medinsight_V0
```

2. Create a `.env` file from `.env.example`:
```bash
cp .env.example .env
```

3. Update the `.env` file with your configuration (especially `SECRET_KEY` and `ENCRYPTION_KEY`)

4. Start all services:
```bash
docker-compose up -d
```

5. Access the application:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Local Development

#### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables (create `.env` file):
```bash
SECRET_KEY=your-secret-key
ENCRYPTION_KEY=your-32-byte-key
DATABASE_URL=postgresql://user:password@localhost:5432/medinsight_db
```

5. Run database migrations (if using Alembic):
```bash
alembic upgrade head
```

6. Start the server:
```bash
uvicorn app.main:app --reload
```

#### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

## Project Structure

```
medinsight_V0/
├── backend/
│   ├── app/
│   │   ├── api/v1/routes/    # API endpoints
│   │   ├── core/              # Core configuration
│   │   ├── db/                # Database models
│   │   ├── services/          # Business logic
│   │   ├── schemas/           # Pydantic schemas
│   │   └── utils/             # Utility functions
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/       # React components
│   │   ├── pages/             # Page components
│   │   ├── hooks/             # Custom hooks
│   │   └── services/          # API services
│   └── package.json
├── docker-compose.yml
└── README.md
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login with MFA
- `POST /api/v1/auth/refresh` - Refresh access token
- `POST /api/v1/auth/logout` - Logout

### Patients
- `GET /api/v1/patients` - List patients
- `GET /api/v1/patients/{id}` - Get patient details
- `POST /api/v1/patients` - Create patient
- `PUT /api/v1/patients/{id}` - Update patient

### Reports
- `GET /api/v1/reports/patient/{patient_id}` - Get patient reports
- `GET /api/v1/reports/{id}` - Get report details
- `POST /api/v1/uploads` - Upload report

### Insights
- `GET /api/v1/insights/report/{report_id}` - Get insights
- `POST /api/v1/insights/report/{report_id}/generate` - Generate insights

## Security Features

- JWT-based authentication with short-lived access tokens
- Refresh tokens stored in HttpOnly cookies
- MFA (TOTP) support
- AES-256 encryption for file storage
- Role-based access control (RBAC)
- CORS protection
- Input validation and sanitization

## Development

### Running Tests
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### Code Formatting
```bash
# Backend
black .
isort .

# Frontend
npm run lint
```

## Production Deployment

1. Update `.env` with production values
2. Set `DEBUG=false`
3. Use strong `SECRET_KEY` and `ENCRYPTION_KEY`
4. Configure proper CORS origins
5. Set up SSL/TLS certificates
6. Configure database backups
7. Set up monitoring and logging

## License

Proprietary - All rights reserved

## Support

For issues and questions, please contact the development team.

