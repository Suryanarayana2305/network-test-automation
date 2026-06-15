"""Report Schemas - Pydantic models for report operations"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class ReportFormat(str, Enum):
    """Report output format"""
    HTML = "html"
    PDF = "pdf"
    CSV = "csv"
    JSON = "json"


class ReportStatus(str, Enum):
    """Report generation status"""
    PENDING = "pending"
    GENERATING = "generating"
    COMPLETED = "completed"
    FAILED = "failed"


class ReportBase(BaseModel):
    """Base report schema"""
    name: str = Field(..., min_length=1, max_length=255, description="Report name")
    description: Optional[str] = Field(None, description="Report description")
    format: ReportFormat = Field(ReportFormat.HTML, description="Report format")


class ReportGenerateRequest(ReportBase):
    """Generate report request schema"""
    device_ids: List[int] = Field(..., min_items=1, description="List of device IDs")
    test_run_ids: Optional[List[int]] = Field(None, description="Specific test runs")
    include_charts: bool = Field(True, description="Include charts")
    include_statistics: bool = Field(True, description="Include statistics")
    include_recommendations: bool = Field(True, description="Include recommendations")


class ReportResponse(ReportBase):
    """Report response schema"""
    id: int
    status: ReportStatus
    file_path: Optional[str]
    file_size: Optional[int] = Field(None, description="File size in bytes")
    test_count: int
    success_rate: float
    generated_by: str
    created_at: datetime
    completed_at: Optional[datetime]
    
    class Config:
        from_attributes = True


class ReportDetailResponse(ReportResponse):
    """Detailed report response schema"""
    devices: List[Dict[str, Any]]
    test_results: List[Dict[str, Any]]
    statistics: Dict[str, Any]
    recommendations: Optional[List[str]] = None


class ReportExportRequest(BaseModel):
    """Export report request schema"""
    report_id: int = Field(..., description="Report ID")
    format: ReportFormat = Field(..., description="Export format")
    include_raw_data: bool = Field(False, description="Include raw test data")


class ReportListResponse(BaseModel):
    """Report list response schema"""
    total: int
    page: int
    page_size: int
    reports: List[ReportResponse]


class ReportStatisticsResponse(BaseModel):
    """Report statistics response schema"""
    total_devices: int
    total_tests: int
    passed_tests: int
    failed_tests: int
    success_rate: float
    average_test_duration: float
    tests_by_type: Dict[str, int]
    devices_by_type: Dict[str, int]
    devices_by_status: Dict[str, int]
