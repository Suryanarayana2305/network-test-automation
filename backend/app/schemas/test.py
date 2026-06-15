"""Test Schemas - Pydantic models for test operations"""
from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class TestType(str, Enum):
    """Test types"""
    INTERFACE = "interface"
    ROUTE = "route"
    DNS = "dns"
    DHCP = "dhcp"
    ARP = "arp"
    VLAN = "vlan"
    BGP = "bgp"
    OSPF = "ospf"
    REACHABILITY = "reachability"


class TestStatus(str, Enum):
    """Test execution status"""
    PENDING = "pending"
    RUNNING = "running"
    PASSED = "passed"
    FAILED = "failed"
    TIMEOUT = "timeout"
    ERROR = "error"


class TestCaseBase(BaseModel):
    """Base test case schema"""
    name: str = Field(..., min_length=1, max_length=255, description="Test case name")
    description: Optional[str] = Field(None, description="Test description")
    test_type: TestType = Field(..., description="Type of test")
    is_active: bool = Field(True, description="Test is active")


class TestCaseCreate(TestCaseBase):
    """Create test case schema"""
    parameters: Dict[str, Any] = Field(..., description="Test parameters")
    expected_result: Optional[str] = Field(None, description="Expected test result")


class TestCaseUpdate(BaseModel):
    """Update test case schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    test_type: Optional[TestType] = None
    parameters: Optional[Dict[str, Any]] = None
    expected_result: Optional[str] = None
    is_active: Optional[bool] = None


class TestCaseResponse(TestCaseBase):
    """Test case response schema"""
    id: int
    parameters: Dict[str, Any]
    expected_result: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class TestExecutionRequest(BaseModel):
    """Test execution request schema"""
    device_id: int = Field(..., description="Device ID")
    test_case_id: Optional[int] = Field(None, description="Test case ID")
    test_type: Optional[TestType] = Field(None, description="Test type")
    parameters: Optional[Dict[str, Any]] = Field(None, description="Test parameters")
    timeout: int = Field(60, ge=5, le=300, description="Test timeout in seconds")
    
    @validator('test_case_id', 'test_type')
    def validate_test_identifier(cls, v, values):
        """Validate either test_case_id or test_type is provided"""
        if not values.get('test_case_id') and not values.get('test_type'):
            raise ValueError('Either test_case_id or test_type must be provided')
        return v


class BulkTestExecutionRequest(BaseModel):
    """Bulk test execution request schema"""
    device_ids: List[int] = Field(..., min_items=1, description="List of device IDs")
    test_case_ids: Optional[List[int]] = Field(None, min_items=1, description="List of test case IDs")
    test_types: Optional[List[TestType]] = Field(None, min_items=1, description="List of test types")
    timeout: int = Field(60, ge=5, le=300, description="Test timeout in seconds")


class TestResultBase(BaseModel):
    """Base test result schema"""
    status: TestStatus
    passed: bool
    message: str
    output: Optional[str] = None
    duration: float = Field(..., description="Test duration in seconds")


class TestResultResponse(TestResultBase):
    """Test result response schema"""
    id: int
    test_run_id: int
    device_id: int
    test_type: TestType
    parameters: Dict[str, Any]
    error: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class TestRunResponse(BaseModel):
    """Test run response schema"""
    id: int
    device_id: int
    status: TestStatus
    total_tests: int
    passed_tests: int
    failed_tests: int
    success_rate: float
    duration: float
    started_at: datetime
    completed_at: Optional[datetime]
    results: List[TestResultResponse] = []
    
    class Config:
        from_attributes = True


class TestHistoryRequest(BaseModel):
    """Test history filter request"""
    device_id: Optional[int] = None
    test_type: Optional[TestType] = None
    status: Optional[TestStatus] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    page: int = Field(1, ge=1, description="Page number")
    page_size: int = Field(10, ge=1, le=100, description="Page size")


class TestHistoryResponse(BaseModel):
    """Test history response schema"""
    total: int
    page: int
    page_size: int
    results: List[TestRunResponse]


class TestStatisticsResponse(BaseModel):
    """Test statistics response schema"""
    total_tests: int
    passed_tests: int
    failed_tests: int
    success_rate: float
    average_duration: float
    total_devices_tested: int
    tests_by_type: Dict[str, int]
    tests_by_status: Dict[str, int]
