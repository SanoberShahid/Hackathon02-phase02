from typing import Any, Dict
from fastapi import Response
from fastapi.responses import JSONResponse


def success_response(data: Any = None, message: str = "Success", status_code: int = 200) -> JSONResponse:
    """
    Standardized success response
    """
    response_data = {
        "success": True,
        "message": message,
        "data": data
    }
    return JSONResponse(content=response_data, status_code=status_code)


def error_response(error: str, message: str = "An error occurred", status_code: int = 400) -> JSONResponse:
    """
    Standardized error response
    """
    response_data = {
        "success": False,
        "error": error,
        "message": message
    }
    return JSONResponse(content=response_data, status_code=status_code)


def paginated_response(
    data: Any, 
    total: int, 
    page: int = 1, 
    limit: int = 10, 
    message: str = "Success"
) -> Dict[str, Any]:
    """
    Standardized paginated response
    """
    return {
        "success": True,
        "message": message,
        "data": data,
        "pagination": {
            "total": total,
            "page": page,
            "limit": limit,
            "pages": (total + limit - 1) // limit
        }
    }