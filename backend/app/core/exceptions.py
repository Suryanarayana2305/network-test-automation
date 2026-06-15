"""Custom Exception Hierarchy"""
from fastapi import status
from typing import Optional, Any, Dict


class AppException(Exception):
    """Base application exception"""
    
    def __init__(
        self,
        message: str,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        error_code: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code or "INTERNAL_ERROR"
        self.details = details or {}
        super().__init__(self.message)


class AuthenticationException(AppException):
    """Authentication failed"""
    
    def __init__(
        self,
        message: str = "Authentication failed",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            status_code=status.HTTP_401_UNAUTHORIZED,
            error_code="AUTHENTICATION_FAILED",
            details=details,
        )


class AuthorizationException(AppException):
    """Authorization failed (insufficient permissions)"""
    
    def __init__(
        self,
        message: str = "You do not have permission to perform this action",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            status_code=status.HTTP_403_FORBIDDEN,
            error_code="AUTHORIZATION_FAILED",
            details=details,
        )


class ResourceNotFoundException(AppException):
    """Resource not found"""
    
    def __init__(
        self,
        resource: str = "Resource",
        resource_id: Optional[Any] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        message = f"{resource} not found"
        if resource_id:
            message += f" (ID: {resource_id})"
        
        super().__init__(
            message=message,
            status_code=status.HTTP_404_NOT_FOUND,
            error_code="RESOURCE_NOT_FOUND",
            details=details or {"resource": resource, "id": resource_id},
        )


class ValidationException(AppException):
    """Validation error"""
    
    def __init__(
        self,
        message: str = "Validation failed",
        field: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            error_code="VALIDATION_ERROR",
            details=details or {"field": field},
        )


class ConflictException(AppException):
    """Resource conflict (e.g., duplicate entry)"""
    
    def __init__(
        self,
        message: str = "Resource conflict",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            status_code=status.HTTP_409_CONFLICT,
            error_code="CONFLICT",
            details=details,
        )


class RateLimitException(AppException):
    """Rate limit exceeded"""
    
    def __init__(
        self,
        message: str = "Rate limit exceeded",
        retry_after: Optional[int] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            error_code="RATE_LIMIT_EXCEEDED",
            details=details or {"retry_after": retry_after},
        )


class SSHException(AppException):
    """SSH connection error"""
    
    def __init__(
        self,
        message: str = "SSH connection failed",
        host: Optional[str] = None,
        port: Optional[int] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            error_code="SSH_ERROR",
            details=details or {"host": host, "port": port},
        )


class DatabaseException(AppException):
    """Database operation error"""
    
    def __init__(
        self,
        message: str = "Database error",
        operation: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            error_code="DATABASE_ERROR",
            details=details or {"operation": operation},
        )


class ExternalServiceException(AppException):
    """External service error"""
    
    def __init__(
        self,
        service: str = "External Service",
        message: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        msg = message or f"{service} is unavailable"
        super().__init__(
            message=msg,
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            error_code="EXTERNAL_SERVICE_ERROR",
            details=details or {"service": service},
        )


class InvalidCredentialsException(AuthenticationException):
    """Invalid username or password"""
    
    def __init__(self, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message="Invalid username or password",
            details=details,
        )
        self.error_code = "INVALID_CREDENTIALS"


class TokenExpiredException(AuthenticationException):
    """Token has expired"""
    
    def __init__(self, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message="Token has expired",
            details=details,
        )
        self.error_code = "TOKEN_EXPIRED"


class InvalidTokenException(AuthenticationException):
    """Invalid or malformed token"""
    
    def __init__(self, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message="Invalid token",
            details=details,
        )
        self.error_code = "INVALID_TOKEN"


class DeviceNotReachableException(SSHException):
    """Device is not reachable"""
    
    def __init__(
        self,
        hostname: str,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=f"Device '{hostname}' is not reachable",
            host=hostname,
            details=details,
        )
        self.error_code = "DEVICE_NOT_REACHABLE"


class TestExecutionException(AppException):
    """Test execution error"""
    
    def __init__(
        self,
        message: str = "Test execution failed",
        test_id: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            error_code="TEST_EXECUTION_ERROR",
            details=details or {"test_id": test_id},
        )
