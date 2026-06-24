from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.routers.questions import router as questions_router

app = FastAPI(
    title="AI Question Generator API",
    description="A FastAPI backend to generate MCQ and Coding questions using the Groq API.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS to allow all origins for easy integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom exception handler for request validation errors
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "error": "Validation Error",
            "details": exc.errors()
        }
    )

# Simple health check endpoint
@app.get("/", summary="Health Check", tags=["System"])
async def root():
    return {
        "status": "healthy",
        "service": "AI Question Generator API"
    }

# Include routers
app.include_router(questions_router, tags=["Questions"])
