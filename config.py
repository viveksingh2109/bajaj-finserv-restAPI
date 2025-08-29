import os
import re
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import validator


class Settings(BaseSettings):
    # User information with fallback defaults
    full_name: str = "john_doe"
    dob: str = "17091999"
    email: str = "john@xyz.com"
    roll_number: str = "ABCD123"
    
    # API limits
    max_items: int = 10000
    max_item_length: int = 10000
    
    # Logging level
    log_level: str = "INFO"
    
    @validator('dob')
    def validate_dob(cls, v):
        """Accept various DOB formats and convert to ddmmyyyy"""
        # Already in ddmmyyyy format
        if re.match(r'^\d{8}$', v):
            return v
        
        # dd-mm-yyyy format
        if re.match(r'^\d{2}-\d{2}-\d{4}$', v):
            day, month, year = v.split('-')
            return f"{day}{month}{year}"
        
        # yyyy-mm-dd format
        if re.match(r'^\d{4}-\d{2}-\d{2}$', v):
            year, month, day = v.split('-')
            return f"{day}{month}{year}"
            
        # If invalid format, return default
        return "17091999"
    
    @validator('full_name')
    def process_full_name(cls, v):
        """Convert to lowercase and replace spaces with underscores"""
        return v.lower().replace(' ', '_').replace('\t', '_')
    
    class Config:
        env_prefix = ""
        case_sensitive = False
        env_file = ".env"


# Global settings instance
settings = Settings()


def build_user_id(full_name: Optional[str] = None, dob: Optional[str] = None) -> str:
    """Build user_id in format full_name_ddmmyyyy"""
    # Use provided values or fall back to settings
    name = full_name or settings.full_name
    date_of_birth = dob or settings.dob
    
    # Process full_name
    processed_name = name.lower().replace(' ', '_').replace('\t', '_')
    processed_name = re.sub(r'\s+', '_', processed_name)
    
    # Process DOB to ddmmyyyy format
    if re.match(r'^\d{8}$', date_of_birth):
        processed_dob = date_of_birth
    elif re.match(r'^\d{2}-\d{2}-\d{4}$', date_of_birth):
        day, month, year = date_of_birth.split('-')
        processed_dob = f"{day}{month}{year}"
    elif re.match(r'^\d{4}-\d{2}-\d{2}$', date_of_birth):
        year, month, day = date_of_birth.split('-')
        processed_dob = f"{day}{month}{year}"
    else:
        processed_dob = "17091999"
    
    return f"{processed_name}_{processed_dob}"
