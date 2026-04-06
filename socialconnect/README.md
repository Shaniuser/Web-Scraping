# SocialConnect

A modern, production-ready social media backend API built with FastAPI, SQLAlchemy, PostgreSQL, Celery, and Redis.

## Features

- **User Authentication**: JWT-based authentication with secure password hashing
- **Post Management**: Create, read, update, and delete posts
- **Real-time Notifications**: WebSocket support for real-time user notifications
- **Background Tasks**: Celery integration for asynchronous task processing (e.g., sending emails)
- **Database Migrations**: Alembic for version-controlled database schema migrations
- **Docker Support**: Multi-stage Docker builds for production-ready containers
- **CI/CD Pipeline**: GitHub Actions workflow for automated testing and deployment
- **AWS Ready**: Production deployment guide for AWS ECS, Fargate, RDS, and ElastiCache

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy 2.0 (Async)
- **Migrations**: Alembic
- **Task Queue**: Celery with Redis
- **Authentication**: JWT (python-jose)
- **Password Hashing**: Passlib (bcrypt)
- **Testing**: Pytest with pytest-asyncio
- **Containerization**: Docker & Docker Compose
- **Cloud**: AWS (ECS, Fargate, RDS, ElastiCache, ECR)

## Quick Start

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- PostgreSQL (or use the Docker container)
- Redis (or use the Docker container)

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd socialconnect
   ```

2. **Create a virtual environment and install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Start services with Docker Compose**
   ```bash
   docker-compose up --build
   ```

5. **Access the API**
   - API Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

### Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_endpoints/test_auth.py
```

### Database Migrations

```bash
# Generate a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1
```

## Project Structure

```
socialconnect/
├── alembic/                  # Database migrations
├── app/
│   ├── api/v1/endpoints/     # API route handlers
│   ├── core/                 # Core utilities (config, security, etc.)
│   ├── db/                   # Database configuration
│   ├── models/               # SQLAlchemy models
│   ├── schemas/              # Pydantic schemas
│   ├── worker/               # Celery tasks and configuration
│   └── main.py               # FastAPI application entry point
├── tests/                    # Test suite
├── .github/workflows/        # CI/CD pipeline
├── docker-compose.yml        # Local development services
├── Dockerfile                # Production container image
└── requirements.txt          # Python dependencies
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get access token
- `WS /api/v1/auth/ws/{user_id}` - WebSocket connection for real-time notifications

### Users
- `GET /api/v1/users/me` - Get current user info
- `PUT /api/v1/users/me` - Update current user

### Posts
- `GET /api/v1/posts/` - List all posts
- `GET /api/v1/posts/{post_id}` - Get a specific post
- `POST /api/v1/posts/` - Create a new post (requires authentication)
- `PUT /api/v1/posts/{post_id}` - Update a post (author only)
- `DELETE /api/v1/posts/{post_id}` - Delete a post (author only)

## Production Deployment

See the full deployment guide in the documentation for deploying to AWS using:
- Amazon ECS with Fargate
- Amazon RDS for PostgreSQL
- Amazon ElastiCache for Redis
- Amazon ECR for container registry
- AWS Secrets Manager for secure credential management

## License

MIT
