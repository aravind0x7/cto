# OT Simulation Platform

A comprehensive operational technology (OT) simulation environment for testing, training, and vulnerability research in industrial control systems.

## Project Overview

The OT Simulation Platform provides a realistic environment to simulate various OT protocols and vulnerabilities, enabling security researchers, engineers, and training personnel to understand and mitigate risks in operational technology environments.

## Architecture Overview

```
backend/
├── app/                 # FastAPI application entry point
│   └── main.py         # Main app factory and configuration
├── api/                # REST and WebSocket API endpoints
│   ├── health.py       # Health check endpoint
│   ├── scenarios.py    # Scenario management endpoints
│   └── websocket.py    # WebSocket streaming endpoints
├── simulation/         # Core simulation engine
│   └── engine.py       # Simulation execution logic
├── protocols/          # OT protocol handlers
│   └── handler.py      # Protocol parsing and encoding
├── vulnerabilities/    # Vulnerability definitions
│   └── definitions.py  # Vulnerability database
└── config.py          # Application configuration management
```

## Technology Stack

- **Python 3.11+**: Core programming language
- **FastAPI**: Modern async web framework
- **Uvicorn**: ASGI server
- **Pydantic**: Data validation and settings management
- **WebSockets**: Real-time simulation streaming
- **Ruff**: Fast Python linter
- **Black**: Code formatter
- **MyPy**: Static type checker
- **Pytest**: Testing framework

## Getting Started

### Prerequisites

- Python 3.11 or higher
- Poetry (Python dependency manager)

### Installation

1. **Clone the repository** (if not already done):
   ```bash
   git clone <repository-url>
   cd ot-simulation-platform
   ```

2. **Install Poetry** (if not already installed):
   ```bash
   curl -sSL https://install.python-poetry.org | python3 -
   ```

3. **Install dependencies**:
   ```bash
   poetry install
   ```

4. **Set up environment variables**:
   ```bash
   cp .env.example .env
   ```

### Running the Development Server

#### Option 1: Using the run script
```bash
./run.sh
```

#### Option 2: Using Poetry directly
```bash
poetry run uvicorn backend.app.main:app --reload
```

#### Option 3: Using Docker Compose
```bash
docker-compose up
```

The API will be available at `http://localhost:8000`

### API Documentation

Once the server is running, interactive API documentation is available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Health Check
- **GET** `/health` - Server health check
  ```json
  {
    "status": "healthy",
    "message": "OT Simulation Platform is running"
  }
  ```

### Scenarios
- **GET** `/scenarios` - List available scenarios
- **GET** `/scenarios/{scenario_id}` - Get scenario details

### WebSocket
- **WS** `/ws/stream` - Real-time simulation data streaming
  - Accepts connections and sends periodic heartbeat messages
  - Echo functionality for client messages

## Development Workflows

### Running Tests
```bash
poetry run pytest
```

### Code Formatting
```bash
poetry run black backend tests
```

### Linting
```bash
poetry run ruff check backend tests
poetry run ruff check backend tests --fix  # Auto-fix issues
```

### Type Checking
```bash
poetry run mypy backend
```

### Run All Checks
```bash
poetry run ruff check backend
poetry run black --check backend
poetry run mypy backend
poetry run pytest
```

## Configuration

The application uses `pydantic-settings` for configuration management. Settings can be configured via:

1. **Environment variables** (prefixed with the setting name in UPPERCASE)
2. **.env file** (see `.env.example` for available options)

### Key Configuration Options

```
APP_NAME=OT Simulation Platform
DEBUG=true
LOG_LEVEL=INFO
HOST=0.0.0.0
PORT=8000
WS_HEARTBEAT_INTERVAL=5.0
WS_HEARTBEAT_TIMEOUT=10.0
```

## Module Structure

### `backend.app.main`
Entry point containing the FastAPI application factory and lifespan management.

### `backend.api`
RESTful and WebSocket API endpoints:
- `health.py` - Health check endpoint
- `scenarios.py` - Scenario management
- `websocket.py` - WebSocket connections and streaming

### `backend.simulation`
Core simulation engine for executing OT scenarios and managing state.

### `backend.protocols`
Protocol handlers for various OT protocols (Modbus, PROFINET, OPC UA, DNP3, etc.)

### `backend.vulnerabilities`
Vulnerability definitions and tracking system.

### `backend.config`
Application configuration using Pydantic Settings with environment variable support.

## Docker Support

### Build the Docker image
```bash
docker build -t ot-sim-platform:latest .
```

### Run the container
```bash
docker run -p 8000:8000 ot-sim-platform:latest
```

### Using Docker Compose (recommended for development)
```bash
docker-compose up
```

## CI/CD Integration

The project is configured with tools ready for CI/CD integration:

- **Ruff**: Fast linting (`.ruff.toml` configuration in `pyproject.toml`)
- **Black**: Code formatting
- **MyPy**: Type checking
- **Pytest**: Test suite

These tools can be integrated into GitHub Actions, GitLab CI, or other CI/CD platforms.

## Contributing Guidelines

1. **Code Style**: All code must pass `black` and `ruff` checks
2. **Type Safety**: Use type hints and ensure `mypy` passes
3. **Testing**: Write tests for new features and ensure all tests pass
4. **Documentation**: Update README and docstrings for API changes

## Future Enhancements

- Real scenario simulation logic
- Database persistence (e.g., PostgreSQL)
- Advanced authentication and authorization
- Protocol-specific vulnerability injection
- Metrics and monitoring integration
- Multi-user session management
- Scenario state persistence

## License

[License information to be added]

## Support

For issues, questions, or contributions, please refer to the project's issue tracker or contact the team.
