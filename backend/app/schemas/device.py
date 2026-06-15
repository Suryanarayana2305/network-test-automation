"""Device Schemas - Pydantic models for device operations"""
from pydantic import BaseModel, Field, IPvAnyAddress, validator
from typing import Optional, List
from datetime import datetime
from enum import Enum


class DeviceType(str, Enum):
    """Device types"""
    ROUTER = "router"
    SWITCH = "switch"
    FIREWALL = "firewall"
    LOAD_BALANCER = "load_balancer"
    SERVER = "server"


class DeviceOS(str, Enum):
    """Device operating systems"""
    CISCO_IOS = "cisco_ios"
    CISCO_IOSXE = "cisco_iosxe"
    CISCO_IOSXR = "cisco_iosxr"
    JUNIPER_JUNOS = "juniper_junos"
    ARISTA_EOS = "arista_eos"
    LINUX = "linux"


class DeviceAuthType(str, Enum):
    """Device authentication type"""
    PASSWORD = "password"
    SSH_KEY = "ssh_key"


class DeviceBase(BaseModel):
    """Base device schema"""
    hostname: str = Field(..., min_length=1, max_length=255, description="Device hostname")
    ip_address: str = Field(..., description="Device IP address")
    device_type: DeviceType = Field(DeviceType.ROUTER, description="Device type")
    os_type: DeviceOS = Field(DeviceOS.CISCO_IOS, description="Device OS type")
    ssh_port: int = Field(22, ge=1, le=65535, description="SSH port")
    site: Optional[str] = Field(None, max_length=255, description="Site location")
    location: Optional[str] = Field(None, max_length=255, description="Detailed location")
    description: Optional[str] = Field(None, description="Device description")
    is_active: bool = Field(True, description="Device is active")
    
    @validator('ip_address')
    def validate_ip(cls, v):
        """Validate IP address"""
        try:
            IPvAnyAddress(v)
            return v
        except ValueError:
            raise ValueError('Invalid IP address')


class DeviceCreate(DeviceBase):
    """Create device schema"""
    username: str = Field(..., min_length=1, max_length=255, description="SSH username")
    password: Optional[str] = Field(None, description="SSH password")
    ssh_key_path: Optional[str] = Field(None, description="SSH key file path")
    auth_type: DeviceAuthType = Field(DeviceAuthType.PASSWORD, description="Authentication type")
    
    @validator('password', 'ssh_key_path')
    def validate_auth(cls, v, values):
        """Validate authentication configuration"""
        auth_type = values.get('auth_type')
        
        if auth_type == DeviceAuthType.PASSWORD and not values.get('password'):
            raise ValueError('Password required for password authentication')
        
        if auth_type == DeviceAuthType.SSH_KEY and not values.get('ssh_key_path'):
            raise ValueError('SSH key path required for SSH key authentication')
        
        return v


class DeviceUpdate(BaseModel):
    """Update device schema"""
    hostname: Optional[str] = Field(None, min_length=1, max_length=255)
    ip_address: Optional[str] = None
    device_type: Optional[DeviceType] = None
    os_type: Optional[DeviceOS] = None
    ssh_port: Optional[int] = Field(None, ge=1, le=65535)
    site: Optional[str] = Field(None, max_length=255)
    location: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    is_active: Optional[bool] = None
    username: Optional[str] = Field(None, min_length=1, max_length=255)
    password: Optional[str] = None
    ssh_key_path: Optional[str] = None


class DeviceResponse(DeviceBase):
    """Device response schema"""
    id: int
    is_reachable: bool
    last_check_time: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class DeviceDetailResponse(DeviceResponse):
    """Detailed device response schema"""
    total_tests: int = 0
    passed_tests: int = 0
    failed_tests: int = 0
    last_error: Optional[str] = None


class ConnectivityTestRequest(BaseModel):
    """Test device connectivity request"""
    timeout: int = Field(30, ge=5, le=300, description="Connection timeout in seconds")


class ConnectivityTestResponse(BaseModel):
    """Test device connectivity response"""
    device_id: int
    hostname: str
    is_reachable: bool
    response_time: float = Field(..., description="Response time in seconds")
    message: str
    error: Optional[str] = None


class BulkDeviceActionRequest(BaseModel):
    """Bulk device action request"""
    device_ids: List[int] = Field(..., min_items=1, description="List of device IDs")
    action: str = Field(..., description="Action to perform (test_connectivity, delete)")


class DeviceListResponse(BaseModel):
    """Device list response schema"""
    total: int
    page: int
    page_size: int
    devices: List[DeviceResponse]
