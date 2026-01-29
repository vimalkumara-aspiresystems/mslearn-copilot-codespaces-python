# How to Run This Project

This project is a containerized Python FastAPI application that provides a JSON API with multiple endpoints.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Docker (optional, for containerized deployment)

## Installation

1. **Install dependencies** from requirements.txt:

```bash
pip install -r requirements.txt
```

The project requires:
- `fastapi==0.109.1` - Web framework
- `pydantic` - Data validation
- `uvicorn[standard]` - ASGI server

## Running the Application

### Option 1: Local Development Server

Start the development server with automatic reload:

```bash
uvicorn webapp.main:app --reload
```

The server will start at `http://localhost:8000`

### Option 2: Production Server

Run without auto-reload for production:

```bash
uvicorn webapp.main:app --host 0.0.0.0 --port 8000
```

### Option 3: Using Codespaces

If you're using GitHub Codespaces, the application is configured to start automatically via the `postAttachCommand` in .devcontainer/devcontainer.json.

## Accessing the Application

Once running, access the application through:

- **Web UI**: `http://localhost:8000/` - Interactive landing page
- **API Documentation**: `http://localhost:8000/docs` - Swagger UI (interactive API testing)
- **Alternative Docs**: `http://localhost:8000/redoc` - ReDoc documentation

## API Endpoints

### 1. Root Endpoint
- **URL**: `GET /`
- **Response**: HTML landing page with links to documentation

### 2. Generate Token
- **URL**: `POST /generate`
- **Request Body**:
```json
{
  "length": 20
}
```
- **Response**: 
```json
{
  "token": "pseudo-random-token-string"
}
```
- **Description**: Generates a pseudo-random base64-encoded token (default length: 20 characters)

### 3. Get Cities by Country
- **URL**: `GET /cities/{country}`
- **Parameters**: `country` (string) - Country name (case-insensitive)
- **Response**: 
```json
{
  "country": "spain",
  "cities": ["Madrid", "Barcelona", "Valencia", "Seville", "Bilbao"]
}
```
- **Supported Countries**: USA, Canada, UK, France, Japan, Spain

## Running Tests

The project includes unit tests in webapp/test_main.py.

### Run all tests:

```bash
python -m pytest webapp/test_main.py -v
```

### Run specific test:

```bash
python -m pytest webapp/test_main.py::test_get_cities_spain -v
```

### Using VS Code Test Explorer

1. Open VS Code
2. Go to the Testing panel (test icon in sidebar)
3. Click "Run All Tests" or run individual tests

## Project Structure

```
.
├── webapp/
│   ├── main.py                 # Main FastAPI application
│   ├── test_main.py           # Unit tests
│   └── static/
│       ├── index.html         # Landing page
│       └── bootstrap.min.css   # Styling
├── requirements.txt            # Python dependencies
└── .devcontainer/
    ├── devcontainer.json      # Codespaces configuration
    └── Dockerfile             # Container image definition
```

## Troubleshooting

### Port Already in Use

If port 8000 is already in use, specify a different port:

```bash
uvicorn webapp.main:app --port 8001
```

### Module Not Found

Ensure you're in the project root directory and have installed dependencies:

```bash
pip install -r requirements.txt
```

### Import Errors

Make sure you're running commands from the project root directory, not from inside the `webapp` folder.

## Development Workflow

1. Install dependencies: `pip install -r requirements.txt`
2. Start dev server: `uvicorn webapp.main:app --reload`
3. Make code changes
4. Test via `http://localhost:8000/docs`
5. Run unit tests: `python -m pytest webapp/ -v`

## Learn More

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Uvicorn Documentation](https://www.uvicorn.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
