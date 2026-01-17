# Kiwi Ticketing System

A modern, full-stack helpdesk and support ticket management system built with FastAPI and Vue 3.

## Overview

Kiwi is a ticketing system designed to streamline customer support and issue tracking. It provides a multi-role platform where clients can submit support requests, agents can manage and resolve tickets, and admins can oversee the entire operation.

## Features

### Core Functionality
- **Multi-Role Support**: Separate interfaces and permissions for Admins, Agents, and Clients
- **Ticket Management**: Create, assign, track, and resolve support tickets
- **Priority System**: Categorize tickets by priority (Low, Medium, High, Critical)
- **Status Tracking**: Monitor ticket lifecycle (Open, InProgress, Resolved, Closed)
- **Ticket Messaging**: Internal communication and notes on tickets
- **Dashboard & Analytics**: Overview of ticket statistics and metrics
- **Client Portal**: Simplified interface for clients to submit and track requests

### Technical Features
- JWT-based authentication
- RESTful API with OpenAPI documentation
- Database migrations with Alembic
- Responsive UI with TailwindCSS
- Real-time updates with Vue 3 reactivity
- Docker-based deployment

## Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL 18
- **ORM**: SQLAlchemy with asyncpg
- **Migrations**: Alembic
- **Authentication**: JWT tokens

### Frontend
- **Framework**: Vue 3 with TypeScript
- **Build Tool**: Vite
- **State Management**: Pinia
- **Routing**: Vue Router
- **Styling**: TailwindCSS
- **Icons**: Lucide Vue

### DevOps
- **Containerization**: Docker & Docker Compose
- **API Testing**: Bruno

## Getting Started

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for local development)
- Python 3.11+ (for local development)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/gebz97/kiwi.git
   cd kiwi
   ```

2. **Start the application with Docker Compose**
   ```bash
   docker-compose up --build
   ```

   This will start three services:
   - **Database**: PostgreSQL on port 5433
   - **Backend API**: FastAPI on port 8000
   - **Frontend**: Vue dev server on port 5173

3. **Access the application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Initial Setup

The database will be automatically initialized with migrations on first run. You can populate it with test data:

```bash
docker-compose exec db psql -U user -d kiwi -f /path/to/mock/data.pgsql
```

## Development

### Backend Development

```bash
cd server
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend Development

```bash
cd client
npm install
npm run dev
```

### Database Migrations

Create a new migration:
```bash
cd server
alembic revision --autogenerate -m "Description of changes"
```

Apply migrations:
```bash
alembic upgrade head
```

### API Testing

Use Bruno for API testing. The collection is located in the `bruno/` directory.

## Project Structure

```
kiwi/
├── client/              # Vue 3 frontend application
│   ├── src/
│   │   ├── api/        # API client
│   │   ├── components/ # Vue components
│   │   ├── router/     # Vue Router configuration
│   │   ├── stores/     # Pinia stores
│   │   └── views/      # Page components
│   └── package.json
├── server/             # FastAPI backend application
│   ├── app/
│   │   ├── routers/    # API endpoints
│   │   ├── service/    # Business logic
│   │   ├── repository/ # Data access layer
│   │   ├── models.py   # SQLAlchemy models
│   │   └── main.py     # Application entry point
│   ├── migrations/     # Alembic migrations
│   └── requirements.txt
├── bruno/              # API test collection
├── mock/               # Sample data
└── docker-compose.yml  # Docker orchestration
```

## API Documentation

Once the backend is running, access the interactive API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## User Roles

- **Admin**: Full system access, user management, system configuration
- **Agent**: Ticket management, assignment, resolution
- **Client**: Submit tickets, view own tickets, communicate with support

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the terms specified in the LICENSE file.

## Contact

For questions or support, please open an issue on GitHub.
