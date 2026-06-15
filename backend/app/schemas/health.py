"""Health Check Schemas - Pydantic models for health check operations"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime


class ServiceStatus(BaseModel):
    """Service status schema"""
    status: str = Field(..., description="Service status: ok, degraded, unavailable")
    response_time: Optional[float] = Field(None, description="Response time in ms")
    error: Optional[str] = Field(None, description="Error message if any")


class HealthCheckResponse(BaseModel):
    """Health check response schema"""
    status: str = Field(..., description="Overall health status")
    timestamp: datetime = Field(..., description="Check timestamp")
    version: str = Field(..., description="API version")
    environment: str = Field(..., description="Running environment")
    database: ServiceStatus = Field(..., description="Database status")
    redis: Optional[ServiceStatus] = Field(None, description="Redis status")
    

class DashboardMetrics(BaseModel):
    """Dashboard metrics schema"""
    total_devices: int
    reachable_devices: int
    unreachable_devices: int
    total_tests: int
    passed_tests: int
    failed_tests: int
    success_rate: float
    pending_tests: int
    total_alerts: int
    critical_alerts: int


class DashboardHealthResponse(BaseModel):
    """Dashboard health response schema"""
    status: str = Field(..., description="Overall health status")
    timestamp: datetime = Field(..., description="Check timestamp")
    app_version: str = Field(..., description="Application version")
    environment: str = Field(..., description="Running environment")
    database: ServiceStatus = Field(..., description="Database status")
    redis: Optional[ServiceStatus] = Field(None, description="Redis status")
    metrics: DashboardMetrics = Field(..., description="Dashboard metrics")
    uptime_seconds: Optional[int] = Field(None, description="Application uptime")
