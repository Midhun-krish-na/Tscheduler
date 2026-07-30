# backend/tscheduler/exceptions.py
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

def custom_exception_handler(exc, context):
    """
    Global DRF exception handler to format all error responses into a 
    standardized JSON structure: { "status": "error", "code": ..., "message": ..., "errors": ... }
    """
    # Call DRF's default exception handler first to get the standard response
    response = exception_handler(exc, context)

    if response is not None:
        custom_data = {
            "status": "error",
            "code": response.status_code,
            "message": "An error occurred while processing your request.",
            "errors": {}
        }

        # Handle DRF validation errors (dict or list)
        if isinstance(response.data, dict):
            if "detail" in response.data:
                # E.g., Authentication/Permission errors like 401 or 403
                custom_data["message"] = str(response.data["detail"])
            else:
                # Field-level validation errors (e.g., serializer errors)
                custom_data["message"] = "Validation failed for input fields."
                custom_data["errors"] = response.data
        elif isinstance(response.data, list):
            custom_data["message"] = "Invalid payload list format."
            custom_data["errors"] = {"non_field_errors": response.data}

        response.data = custom_data

    else:
        # Handle unexpected 500 Unhandled Internal Server Errors
        response = Response({
            "status": "error",
            "code": status.HTTP_500_INTERNAL_SERVER_ERROR,
            "message": "An unexpected server error occurred. Please contact system support.",
            "errors": {"server": [str(exc)]}
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return response