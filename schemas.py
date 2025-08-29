from typing import List, Optional, Any
from pydantic import BaseModel, Field, validator


class BFHLRequest(BaseModel):
    """Request model for /bfhl endpoint"""
    data: List[Any] = Field(..., description="Array of elements to process")
    full_name: Optional[str] = Field(None, description="Optional full name")
    dob: Optional[str] = Field(None, description="Optional date of birth")
    email: Optional[str] = Field(None, description="Optional email")
    roll_number: Optional[str] = Field(None, description="Optional roll number")
    
    @validator('data')
    def validate_data_length(cls, v):
        from config import settings
        if len(v) > settings.max_items:
            raise ValueError(f"Data array too large. Maximum {settings.max_items} items allowed.")
        return v


class BFHLResponse(BaseModel):
    """Response model for /bfhl endpoint"""
    is_success: bool = Field(..., description="Operation success status")
    user_id: str = Field(..., description="User ID in format full_name_ddmmyyyy")
    email: str = Field(..., description="User email")
    roll_number: str = Field(..., description="User roll number")
    odd_numbers: List[str] = Field(..., description="Array of odd numbers as strings")
    even_numbers: List[str] = Field(..., description="Array of even numbers as strings")
    alphabets: List[str] = Field(..., description="Array of alphabetic strings in uppercase")
    special_characters: List[str] = Field(..., description="Array of special characters/mixed strings")
    sum: str = Field(..., description="Sum of all numeric values as string")
    concat_string: str = Field(..., description="Concatenated and processed alphabetic characters")


class BFHLGetResponse(BaseModel):
    """Response model for GET /bfhl endpoint"""
    operation_code: int = Field(1, description="Hardcoded operation code")


class ErrorResponse(BaseModel):
    """Error response model"""
    is_success: bool = Field(False, description="Always false for errors")
    error: str = Field(..., description="Error message")
