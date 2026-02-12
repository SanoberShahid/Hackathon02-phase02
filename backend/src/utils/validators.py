from typing import Optional
from pydantic import validator
import re


def validate_username(username: str) -> str:
    """
    Validate username format
    - At least 3 characters
    - Only alphanumeric and underscores
    """
    if len(username) < 3:
        raise ValueError("Username must be at least 3 characters long")
    
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        raise ValueError("Username can only contain letters, numbers, and underscores")
    
    return username


def validate_password(password: str) -> str:
    """
    Validate password strength
    - At least 6 characters
    - Contains at least one letter and one number
    """
    if len(password) < 6:
        raise ValueError("Password must be at least 6 characters long")
    
    if not re.search(r'[a-zA-Z]', password):
        raise ValueError("Password must contain at least one letter")
    
    if not re.search(r'\d', password):
        raise ValueError("Password must contain at least one number")
    
    return password


def validate_email(email: str) -> str:
    """
    Validate email format
    """
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_regex, email):
        raise ValueError("Invalid email format")
    
    return email


def validate_task_title(title: str) -> str:
    """
    Validate task title
    - Required field
    - Between 1 and 255 characters
    """
    if not title or len(title.strip()) == 0:
        raise ValueError("Title is required")
    
    if len(title) > 255:
        raise ValueError("Title must be less than 255 characters")
    
    return title.strip()


def validate_task_description(description: Optional[str]) -> Optional[str]:
    """
    Validate task description
    - Max 1000 characters if provided
    """
    if description and len(description) > 1000:
        raise ValueError("Description must be less than 1000 characters")
    
    return description