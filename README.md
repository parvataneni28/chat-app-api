# Python API Project

A FastAPI boilerplate project with a complete REST API implementation.

## Features

- 🚀 **FastAPI** - Modern, fast web framework for building APIs
- 📝 **Automatic API Documentation** - Interactive docs at `/docs`
- 🔄 **CORS Support** - Cross-origin resource sharing enabled
- ✅ **Pydantic Models** - Data validation and serialization
- 🧪 **Ready for Testing** - Test directory structure included
- 🔧 **Environment Configuration** - Dotenv support

## Quick Start

### Prerequisites

- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd python-api-project
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

5. **Run the application**
   ```bash
   python main.py
   ```

   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload
   ```

6. **Access the API**
   - API: http://localhost:8000
   - Interactive docs: http://localhost:8000/docs
   - Alternative docs: http://localhost:8000/redoc

## API Endpoints

### Base Endpoints
- `GET /` - Welcome message
- `GET /health` - Health check

### Items API
- `GET /items` - Get all items
- `GET /items/{item_id}` - Get item by ID
- `POST /items` - Create new item
- `PUT /items/{item_id}` - Update item
- `DELETE /items/{item_id}` - Delete item

### Example Usage

#### Create an item
```bash
curl -X POST "http://localhost:8000/items" \
     -H "Content-Type: application/json" \
     -d '{"name": "Sample Item", "description": "A test item", "price": 29.99}'
```

#### Get all items
```bash
curl -X GET "http://localhost:8000/items"
```

## Project Structure

```
python-api-project/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── env.example         # Environment variables template
├── .gitignore          # Git ignore file
└── tests/              # Test directory
```

## Development

### Adding New Endpoints

1. Define Pydantic models for request/response validation
2. Create endpoint functions with appropriate decorators
3. Add error handling with HTTPException
4. Update this README with new endpoint documentation

### Testing

Run tests (when implemented):
```bash
pytest
```

### Code Style

This project follows PEP 8 style guidelines. Consider using:
- `black` for code formatting
- `flake8` for linting
- `mypy` for type checking

## Environment Variables

Create a `.env` file based on `env.example`:

```env
# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True

# Database Configuration (for future use)
DATABASE_URL=sqlite:///./app.db

# Security
SECRET_KEY=your-secret-key-here
```

## Production Deployment

For production deployment:

1. **Security**: Configure CORS origins properly
2. **Database**: Replace in-memory storage with a real database
3. **Environment**: Set `DEBUG=False`
4. **HTTPS**: Use a reverse proxy (nginx) with SSL
5. **Process Management**: Use Gunicorn or similar

### Docker Deployment

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License.
