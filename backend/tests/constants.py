"""Test constants and fixtures"""
from app.schemas import UserRole, DeviceType, DeviceOS, TestType, AlertSeverity


# Test Users
TEST_USER_ADMIN = {
    "username": "admin_test",
    "email": "admin@test.com",
    "password": "AdminTest123!",
    "first_name": "Admin",
    "last_name": "User",
    "role": UserRole.ADMIN,
}

TEST_USER_ENGINEER = {
    "username": "engineer_test",
    "email": "engineer@test.com",
    "password": "EngineerTest123!",
    "first_name": "Engineer",
    "last_name": "User",
    "role": UserRole.ENGINEER,
}

TEST_USER_VIEWER = {
    "username": "viewer_test",
    "email": "viewer@test.com",
    "password": "ViewerTest123!",
    "first_name": "Viewer",
    "last_name": "User",
    "role": UserRole.VIEWER,
}

# Test Devices
TEST_DEVICE_ROUTER = {
    "hostname": "router-01.lab.local",
    "ip_address": "192.168.1.1",
    "device_type": DeviceType.ROUTER,
    "os_type": DeviceOS.CISCO_IOS,
    "username": "admin",
    "password": "password123",
    "ssh_port": 22,
    "site": "Lab Site",
    "location": "Building A",
    "description": "Lab Router Device",
}

TEST_DEVICE_SWITCH = {
    "hostname": "switch-01.lab.local",
    "ip_address": "192.168.1.2",
    "device_type": DeviceType.SWITCH,
    "os_type": DeviceOS.CISCO_IOSXE,
    "username": "admin",
    "password": "password123",
    "ssh_port": 22,
    "site": "Lab Site",
    "location": "Building A",
    "description": "Lab Switch Device",
}

# Test Cases
TEST_CASE_INTERFACE = {
    "name": "Interface Status Check",
    "description": "Check if interface is up",
    "test_type": TestType.INTERFACE,
    "parameters": {"interface_name": "Gi0/0/1"},
    "expected_result": "Interface is up",
}

TEST_CASE_REACHABILITY = {
    "name": "Ping Test",
    "description": "Test connectivity via ping",
    "test_type": TestType.REACHABILITY,
    "parameters": {"target_ip": "8.8.8.8"},
    "expected_result": "Ping successful",
}

# Alert templates
TEST_ALERT = {
    "title": "Test Alert",
    "description": "This is a test alert",
    "severity": AlertSeverity.INFO,
    "source": "test_module",
}

# API Endpoints
API_BASE_URL = "/api/v1"

AUTH_ENDPOINTS = {
    "REGISTER": f"{API_BASE_URL}/auth/register",
    "LOGIN": f"{API_BASE_URL}/auth/login",
    "LOGOUT": f"{API_BASE_URL}/auth/logout",
    "REFRESH": f"{API_BASE_URL}/auth/refresh",
}

DEVICE_ENDPOINTS = {
    "LIST": f"{API_BASE_URL}/devices",
    "CREATE": f"{API_BASE_URL}/devices",
    "GET": f"{API_BASE_URL}/devices/{{device_id}}",
    "UPDATE": f"{API_BASE_URL}/devices/{{device_id}}",
    "DELETE": f"{API_BASE_URL}/devices/{{device_id}}",
    "TEST_CONNECTIVITY": f"{API_BASE_URL}/devices/{{device_id}}/test-connectivity",
}

TEST_ENDPOINTS = {
    "RUN": f"{API_BASE_URL}/tests/run",
    "RUN_BULK": f"{API_BASE_URL}/tests/run-bulk",
    "GET": f"{API_BASE_URL}/tests/{{test_id}}",
    "HISTORY": f"{API_BASE_URL}/tests/history",
}

REPORT_ENDPOINTS = {
    "GENERATE": f"{API_BASE_URL}/reports/generate",
    "LIST": f"{API_BASE_URL}/reports",
    "GET": f"{API_BASE_URL}/reports/{{report_id}}",
    "EXPORT": f"{API_BASE_URL}/reports/{{report_id}}/export",
}

ALERT_ENDPOINTS = {
    "LIST": f"{API_BASE_URL}/alerts",
    "GET": f"{API_BASE_URL}/alerts/{{alert_id}}",
    "UPDATE": f"{API_BASE_URL}/alerts/{{alert_id}}",
}

HEALTH_ENDPOINTS = {
    "CHECK": f"{API_BASE_URL}/health",
    "DASHBOARD": f"{API_BASE_URL}/health/dashboard",
}
