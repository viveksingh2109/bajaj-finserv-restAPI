BFHL REST API - Production Ready Implementation

A production-ready REST API implementation following the VIT Full Stack Question Paper specification for the /bfhl endpoint. Built with FastAPI, featuring comprehensive validation, testing, containerization, and deployment support.

--- Features ---

- FastAPI + Pydantic for type safety and validation
- Comprehensive Testing with pytest (unit + integration tests)
- Docker Support with production-ready containerization
- CI/CD Pipeline with GitHub Actions
- Multiple Deployment Options (Railway, Render, Vercel)
- OpenAPI Documentation with Swagger/ReDoc integration

--- API Specification ---

POST /bfhl
Processes an array of data and returns classified results.

Request:
{
  "data": ["a", "1", "334", "4", "R", "$"],
  "full_name": "John Doe", // Optional
  "dob": "17-09-1999", // Optional
  "email": "john@xyz.com", // Optional
  "roll_number": "ABCD123" // Optional
}

Response:
{
  "is_success": true,
  "user_id": "john_doe_17091999",
  "email": "john@xyz.com",
  "roll_number": "ABCD123",
  "odd_numbers": ["1"],
  "even_numbers": ["334", "4"],
  "alphabets": ["A", "R"],
  "special_characters": ["$"],
  "sum": "339",
  "concat_string": "Ra"
}

GET /bfhl
Returns a hardcoded operation code.

Response:
{
  "operation_code": 1
}

--- Local Development ---

Prerequisites:
- Python 3.9+
- Git

Setup:
1. Clone the repository:
   git clone https://github.com/viveksingh2109/bajaj-finserv-restAPI.git
   cd bajaj-finserv-restAPI

2. Create virtual environment:
   python -m venv venv

3. Activate virtual environment:
   On Windows:
   venv\Scripts\activate
   On macOS/Linux:
   source venv/bin/activate

4. Install dependencies:
   pip install -r requirements.txt

5. Run the API:
   uvicorn main:app --reload
   API will be available at http://localhost:8000

Using Docker:
1. Build the image:
   docker build -t bfhl-api .

2. Run the container:
   docker run -p 8000:8000 bfhl-api
   Access at http://localhost:8000

--- Testing ---

Run All Tests:
1. Install dependencies (if not already installed):
   pip install -r requirements.txt

2. Run unit and integration tests:
   pytest -v

3. Run with coverage:
   pytest --cov=. --cov-report=html

Validate with Official Examples:
1. Start the API server (in another terminal):
   uvicorn main:app --reload &

2. Run validation script:
   python validate_examples.py

3. Or test remote endpoint:
   python validate_examples.py https://your-deployed-api.com

--- Example Requests & Responses ---

Example A - Mixed Data:
curl -X POST http://localhost:8000/bfhl -H "Content-Type: application/json" -d '{"data":["a","1","334","4","R","$"]}'

Expected Response:
{
  "is_success": true,
  "user_id": "john_doe_17091999",
  "email": "john@xyz.com",
  "roll_number": "ABCD123",
  "odd_numbers": ["1"],
  "even_numbers": ["334", "4"],
  "alphabets": ["A", "R"],
  "special_characters": ["$"],
  "sum": "339",
  "concat_string": "Ra"
}

Example B - Numbers Only:
curl -X POST http://localhost:8000/bfhl -H "Content-Type: application/json" -d '{"data":["2","4","5","92"]}'

Expected Response:
{
  "is_success": true,
  "user_id": "john_doe_17091999",
  "email": "john@xyz.com",
  "roll_number": "ABCD123",
  "odd_numbers": ["5"],
  "even_numbers": ["2", "4", "92"],
  "alphabets": [],
  "special_characters": [],
  "sum": "103",
  "concat_string": ""
}

Example C - Alphabets Only:
curl -X POST http://localhost:8000/bfhl -H "Content-Type: application/json" -d '{"data":["A","C","Z","c","i"]}'

Expected Response:
{
  "is_success": true,
  "user_id": "john_doe_17091999",
  "email": "john@xyz.com",
  "roll_number": "ABCD123",
  "odd_numbers": [],
  "even_numbers": [],
  "alphabets": ["A", "C", "Z", "C", "I"],
  "special_characters": [],
  "sum": "0",
  "concat_string": "IcZcA"
}

--- Configuration ---

Create a .env file (use .env.example as template):
# User Information (optional - fallback to defaults)
FULL_NAME=john_doe
DOB=17091999
EMAIL=john@xyz.com
ROLL_NUMBER=ABCD123

# API Configuration
MAX_ITEMS=10000
MAX_ITEM_LENGTH=10000
LOG_LEVEL=INFO

--- Deployment ---

Railway:
1. Push your code to GitHub
2. Connect your GitHub repository to Railway
3. Railway will automatically detect and deploy your FastAPI app
4. Set environment variables in Railway dashboard if needed

Render:
1. Connect your GitHub repository to Render
2. Choose "Web Service"
3. Use these settings:
   - Build Command: pip install -r requirements.txt
   - Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
4. Set environment variables in Render dashboard

Vercel:
1. Install Vercel CLI: npm i -g vercel
2. Run `vercel` in your project directory
3. Follow the prompts to deploy

Docker Deployment:
1. Build production image:
   docker build -t bfhl-api .

2. Run with environment variables:
   docker run -p 8000:8000 -e FULL_NAME="Jane Doe" -e DOB="15031995" -e EMAIL="jane@example.com" bfhl-api

--- Project Structure ---

bajaj-finserv-restAPI/
├── main.py
├── schemas.py
├── logic.py
├── config.py
├── requirements.txt
├── Dockerfile
├── Procfile
├── .env.example
├── tests/
│   ├── init.py
│   ├── test_logic.py
│   └── test_api.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── validate_examples.py
└── README.md