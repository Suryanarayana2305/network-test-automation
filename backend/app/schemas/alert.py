"""Alert Schemas - Pydantic models for alert operations"""
from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime
from enum import Enum


class AlertSeverity(str, Enum):
    """Alert severity levels"""
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"


class AlertStatus(str, Enum):
    """Alert status"""
    NEW = "new"
    ACKNOWLEDGED = "acknowledged"
    RESOLVED = "resolved"


class AlertBase(BaseModel):
    """Base alert schema"""
    title: str = Field(..., min_length=1, max_length=255, description="Alert title")
    description: str = Field(..., description="Alert description")
    severity: AlertSeverity = Field(AlertSeverity.INFO, description="Alert severity")
    source: str = Field(..., max_length=255, description="Alert source")


class AlertCreate(AlertBase):
    """Create alert schema"""
    device_id: Optional[int] = Field(None, description="Related device ID")
    test_run_id: Optional[int] = Field(None, description="Related test run ID")
    metadata: Optional[dict] = Field(None, description="Additional metadata")


class AlertUpdate(BaseModel):
    """Update alert schema"""
    status: Optional[AlertStatus] = None
    acknowledged_by: Optional[str] = None
    acknowledgment_message: Optional[str] = None
    resolved_at: Optional[datetime] = None


class AlertResponse(AlertBase):
    """Alert response schema"""
    id: int
    device_id: Optional[int]
    test_run_id: Optional[int]
    status: AlertStatus
    acknowledged_by: Optional[str]
    acknowledgment_message: Optional[str]
    metadata: Optional[dict]
    created_at: datetime
    updated_at: datetime
    acknowledged_at: Optional[datetime]
    resolved_at: Optional[datetime]
    
    class Config:
        from_attributes = True


class AlertListResponse(BaseModel):
    """Alert list response schema"""
    total: int
    page: int
    page_size: int
    alerts: List[AlertResponse]


class AlertStatisticsResponse(BaseModel):
    """Alert statistics response schema"""
    total_alerts: int
    new_alerts: int
    acknowledged_alerts: int
    resolved_alerts: int
    critical_alerts: int
    warning_alerts: int
    info_alerts: int
    alerts_by_device: dict
    recent_alerts: List[AlertResponse]


class AlertFilterRequest(BaseModel):
    """Alert filter request schema"""
    severity: Optional[AlertSeverity] = None
    status: Optional[AlertStatus] = None
    device_id: Optional[int] = None
    source: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    page: int = Field(1, ge=1)
    page_size: int = Field(10, ge=1, le=100)
