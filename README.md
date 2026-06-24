# AI Question Generator API

A production-ready FastAPI backend designed to dynamically generate Multiple Choice Questions (MCQs) and Coding Interview Questions using the Groq API.

---

## 🚀 Features

- **Robust Input Validation**: Strict validation schemas utilizing Pydantic.
- **Dynamic Prompts**: Tailored prompts optimized for Llama-3-based models.
- **Resilient Parsing**: Automatic code fence stripping and fallback parsing for JSON responses.
- **Interactive OpenAPI Documentation**: Built-in Swagger UI (`/docs`) and ReDoc (`/redoc`) configurations.
- **CORS Middleware**: Pre-configured to allow easy front-end integration.

---

## 🛠 Tech Stack

- **Framework**: FastAPI
- **LLM API**: Groq Cloud SDK (Async)
- **Validation**: Pydantic v2
- **Server**: Uvicorn

---

## 📁 Project Structure

```text
assignment-ai-api/
│
├── app/
│   ├── routers/
│   │   └── questions.py      # /generate API Endpoint
│   ├── services/
│   │   └── groq_service.py   # Groq client wrapper and completions handler
│   ├── utils/
│   │   └── parser.py         # LLM JSON parsing & recovery utilities
│   ├── config.py             # App configuration (dotenv loader)
│   ├── main.py               # FastAPI App instance and CORS setup
│   ├── prompts.py            # System/User Prompt templates for Groq
│   └── schemas.py            # Pydantic schemas for requests and responses
│
├── .env.example              # Environment variables template
├── .gitignore                # Git ignore configuration
├── main.py                   # Hello world entry point
├── pyproject.toml            # Project configuration & metadata
├── requirements.txt          # Python dependencies
├── run.py                    # Dev server startup script
└── uv.lock                   # Lockfile for dependencies
```

---

## 💻 Installation & Setup

### 1. Prerequisite
Ensure you have Python 3.10+ installed. Using `uv` or `pip` is recommended.

### 2. Install Dependencies
Set up your virtual environment and install the required dependencies:
```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Copy the template configuration file to `.env`:
```bash
cp .env.example .env
```
Open `.env` and set your Groq API Key:
```env
GROQ_API_KEY=your_actual_groq_api_key_here
GROQ_MODEL=llama-3.1-8b-instant
```

### 4. Run the Application
Start the development server using:
```bash
python run.py
```
The service will start on `http://127.0.0.1:8000`.

---

## 🧪 Testing the API

### Interactive API Docs
Once the server is running, visit:
- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

### Example Requests

#### 1. Generate Multiple Choice Questions (MCQ)
```bash
curl -X POST "http://127.0.0.1:8000/generate" \
     -H "Content-Type: application/json" \
     -d '{
       "topic": "Python",
       "subtopic": "Functions",
       "difficulty": "Medium",
       "question_type": "MCQ",
       "number_of_questions": 2
     }'
```

#### 2. Generate Coding Questions
```bash
curl -X POST "http://127.0.0.1:8000/generate" \
     -H "Content-Type: application/json" \
     -d '{
       "topic": "Python",
       "subtopic": "Functions",
       "difficulty": "Easy",
       "question_type": "Coding",
       "number_of_questions": 1
     }'
```
