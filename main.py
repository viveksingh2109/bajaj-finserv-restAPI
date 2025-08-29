import logging
import time
import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from schemas import BFHLRequest, BFHLResponse, BFHLGetResponse
from logic import process_bfhl_data
from config import settings, build_user_id

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level.upper()),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="BFHL REST API",
    description="Production-ready REST API implementing VIT Full Stack Question Paper /bfhl endpoint",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log all requests for monitoring"""
    start_time = time.time()
    
    # Log request start
    logger.info(f"Request started: {request.method} {request.url}")
    
    try:
        response = await call_next(request)
        process_time = time.time() - start_time
        logger.info(f"Request completed: {request.method} {request.url} - "
                   f"Status: {response.status_code} - Time: {process_time:.3f}s")
        return response
    except Exception as e:
        process_time = time.time() - start_time
        logger.error(f"Request failed: {request.method} {request.url} - "
                    f"Error: {str(e)} - Time: {process_time:.3f}s")
        raise


@app.get("/", tags=["Health"])
async def root():
    """Root endpoint for health check"""
    return {
        "message": "BFHL API is running",
        "version": "1.0.0",
        "endpoints": {
            "POST /bfhl": "Process data array and return classified results",
            "GET /bfhl": "Return operation code"
        }
    }


@app.get("/bfhl", response_model=BFHLGetResponse, tags=["BFHL"])
async def get_bfhl():
    """
    GET /bfhl endpoint
    Returns hardcoded operation_code as specified
    """
    logger.info("GET /bfhl called")
    return BFHLGetResponse(operation_code=1)


@app.post("/bfhl", response_model=BFHLResponse, tags=["BFHL"])
async def post_bfhl(request: BFHLRequest):
    """
    POST /bfhl endpoint
    
    Processes the input data array and returns classified results
    """
    logger.info(f"POST /bfhl called with {len(request.data)} items")
    
    try:
        # Validate item length limits
        for i, item in enumerate(request.data):
            item_str = str(item)
            if len(item_str) > settings.max_item_length:
                raise HTTPException(
                    status_code=413,
                    detail={
                        "is_success": False,
                        "error": f"Item {i} too long. Maximum {settings.max_item_length} characters allowed."
                    }
                )
        
        # Process the data using our logic
        result = process_bfhl_data(request.data)
        
        # Build user_id from request or settings
        user_id = build_user_id(
            full_name=request.full_name,
            dob=request.dob
        )
        
        # Get email and roll_number from request or settings
        email = request.email or settings.email
        roll_number = request.roll_number or settings.roll_number
        
        # Build response
        response_data = BFHLResponse(
            is_success=True,
            user_id=user_id,
            email=email,
            roll_number=roll_number,
            odd_numbers=result['odd_numbers'],
            even_numbers=result['even_numbers'],
            alphabets=result['alphabets'],
            special_characters=result['special_characters'],
            sum=str(result['numeric_sum']),  # Convert to string as required
            concat_string=result['concat_string']
        )
        
        logger.info(f"POST /bfhl successful - processed {len(request.data)} items")
        return response_data
        
    except HTTPException:
        # Re-raise HTTP exceptions (like 413)
        raise
        
    except Exception as e:
        logger.error(f"Error processing /bfhl request: {str(e)}")
        raise HTTPException(
            status_code=400,
            detail={
                "is_success": False,
                "error": f"Invalid request: {str(e)}"
            }
        )


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Custom exception handler to ensure JSON error responses"""
    if isinstance(exc.detail, dict):
        return JSONResponse(
            status_code=exc.status_code,
            content=exc.detail
        )
    else:
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "is_success": False,
                "error": str(exc.detail)
            }
        )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle unexpected errors"""
    logger.error(f"Unexpected error: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={
            "is_success": False,
            "error": "Internal server error"
        }
    )


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
