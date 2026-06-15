"""Enhanced FastAPI Application Factory with Middleware"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.middleware.gzip import GZIPMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from app.config import get_settings
from app.database import init_db
from app.core.logging import setup_logging, get_logger
from app.core.middleware import (
    RequestIdMiddleware,
    RequestLoggingMiddleware,
    ErrorHandlingMiddleware,
)
from app.core.exceptions import AppException
from app.api import auth, devices, tests, reports, alerts, health

import logging

# Setup logging
logger = setup_logging()
app_logger = get_logger(__name__)

# Rate limiter
limiter = Limiter(key_func=get_remote_address)


def create_app() -> FastAPI:
    """Create and configure FastAPI application"""
    settings = get_settings()
    
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="Network Test Automation Framework API",
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
        swagger_ui_parameters={"defaultModelsExpandDepth": 1},
    )
    
    # Add request ID middleware (must be first)
    app.add_middleware(RequestIdMiddleware)
    
    # Add error handling middleware
    app.add_middleware(ErrorHandlingMiddleware)
    
    # Add GZIP compression middleware
    app.add_middleware(GZIPMiddleware, minimum_size=1000)
    
    # Add request logging middleware
    app.add_middleware(RequestLoggingMiddleware)
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
        allow_methods=settings.CORS_ALLOW_METHODS,
        allow_headers=settings.CORS_ALLOW_HEADERS,
    )
    
    # Add trusted host middleware
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=["localhost", "127.0.0.1", "*"]
    )
    
    # Add rate limiting
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
    
    # Initialize database
    try:
        init_db()
        app_logger.info("Database initialized successfully")
    except Exception as e:
        app_logger.error(f"Failed to initialize database: {e}", exc_info=True)
        raise
    
    # Include routers
    app.include_router(health.router, tags=["Health"])
    app.include_router(auth.router, tags=["Authentication"])
    app.include_router(devices.router, tags=["Devices"])
    app.include_router(tests.router, tags=["Tests"])
    app.include_router(reports.router, tags=["Reports"])
    app.include_router(alerts.router, tags=["Alerts"])
    
    # Root endpoint
    @app.get("/", tags=["Info"])
    def read_root():
        """API Root endpoint"""
        return {
            "message": "Network Test Automation Framework API",
            "version": settings.APP_VERSION,
            "docs": "/api/docs",
            "health": "/api/v1/health",
        }
    
    # Exception handlers
    @app.exception_handler(AppException)
    async def app_exception_handler(request, exc: AppException):
        """Handle application exceptions"""
        app_logger.warning(
            f"Application exception: {exc.error_code}",
            extra={
                "error_code": exc.error_code,
                "status_code": exc.status_code,
                "path": request.url.path,
            }
        )
        
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": exc.error_code,
                "message": exc.message,
                "details": exc.details,
                "request_id": getattr(request.state, "request_id", None),
            },
        )
    
    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request, exc: StarletteHTTPException):
        """Handle HTTP exceptions"""
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": "HTTP_ERROR",
                "message": exc.detail,
                "request_id": getattr(request.state, "request_id", None),
            },
        )
    
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request, exc: RequestValidationError):
        """Handle validation exceptions"""
        app_logger.warning(
            f"Validation error: {request.url.path}",
            extra={
                "errors": exc.errors(),
                "path": request.url.path,
            }
        )
        
        return JSONResponse(
            status_code=422,
            content={
                "error": "VALIDATION_ERROR",
                "message": "Request validation failed",
                "details": exc.errors(),
                "request_id": getattr(request.state, "request_id", None),
            },
        )
    
    @app.exception_handler(Exception)
    async def general_exception_handler(request, exc: Exception):
        """Handle unexpected exceptions"""
        app_logger.error(
            f"Unexpected error: {str(exc)}",
            extra={
                "path": request.url.path,
                "method": request.method,
            },
            exc_info=True
        )
        
        return JSONResponse(
            status_code=500,
            content={
                "error": "INTERNAL_SERVER_ERROR",
                "message": "An unexpected error occurred",
                "request_id": getattr(request.state, "request_id", None),
            },
        )
    
    # Startup events
    @app.on_event("startup")
    async def startup_event():
        """Application startup"""
        app_logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
        app_logger.info(f"Environment: {settings.PYTHON_ENV}")
        app_logger.info(f"Debug: {settings.DEBUG}")
        app_logger.info(f"Database: {settings.DATABASE_URL.split('@')[0] if '@' in settings.DATABASE_URL else settings.DATABASE_URL}")
        
        if settings.SCHEDULER_ENABLED:
            app_logger.info("Scheduler enabled")
        
        if settings.REDIS_ENABLED:
            app_logger.info("Redis enabled")
    
    @app.on_event("shutdown")
    async def shutdown_event():
        """Application shutdown"""
        app_logger.info(f"Shutting down {settings.APP_NAME}")
    
    return app


async def _rate_limit_exceeded_handler(request, exc):
    """Handle rate limit exceeded"""
    app_logger.warning(
        f"Rate limit exceeded: {request.url.path}",
        extra={
            "path": request.url.path,
            "client": request.client.host if request.client else None,
        }
    )
    
    return JSONResponse(
        status_code=429,
        content={
            "error": "RATE_LIMIT_EXCEEDED",
            "message": "Rate limit exceeded",
            "request_id": getattr(request.state, "request_id", None),
        },
    )


# Create app instance
app = create_app()
