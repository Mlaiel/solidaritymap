"""
Performance Testing with Locust
Load testing for API endpoints
"""
from locust import HttpUser, task, between
import random
import json


class IA2GOODUser(HttpUser):
    """Simulate IA2GOOD platform user behavior"""
    
    wait_time = between(1, 3)  # Wait 1-3 seconds between tasks
    
    def on_start(self):
        """Called when a user starts - login"""
        # Login to get authentication token
        response = self.client.post("/api/auth/login", json={
            "email": f"test{random.randint(1, 1000)}@ia2good.com",
            "password": "testpassword123"
        })
        
        if response.status_code == 200:
            data = response.json()
            self.token = data.get("access_token")
            self.headers = {"Authorization": f"Bearer {self.token}"}
        else:
            self.token = None
            self.headers = {}
    
    @task(3)
    def view_dashboard(self):
        """View dashboard - most common action"""
        self.client.get("/api/dashboard", headers=self.headers)
    
    @task(2)
    def list_cases(self):
        """List solidarity cases"""
        self.client.get("/api/ia2good/cases", headers=self.headers)
    
    @task(1)
    def create_case(self):
        """Create a new solidarity case"""
        self.client.post("/api/ia2good/cases", json={
            "title": f"Test Case {random.randint(1, 10000)}",
            "description": "Performance test case",
            "category": "emergency",
            "location": {
                "lat": 48.8566 + random.uniform(-0.1, 0.1),
                "lng": 2.3522 + random.uniform(-0.1, 0.1)
            }
        }, headers=self.headers)
    
    @task(2)
    def view_profile(self):
        """View user profile"""
        self.client.get("/api/users/me", headers=self.headers)
    
    @task(1)
    def get_notifications(self):
        """Get user notifications"""
        self.client.get("/api/notifications", headers=self.headers)


class AuthenticationUser(HttpUser):
    """Test authentication endpoints"""
    
    wait_time = between(1, 2)
    
    @task
    def register(self):
        """Test user registration"""
        self.client.post("/api/auth/register", json={
            "email": f"newuser{random.randint(1, 100000)}@test.com",
            "password": "SecurePass123!",
            "full_name": "Test User"
        })
    
    @task(3)
    def login(self):
        """Test user login"""
        self.client.post("/api/auth/login", json={
            "email": "test@ia2good.com",
            "password": "testpassword123"
        })


class FileUploadUser(HttpUser):
    """Test file upload endpoints"""
    
    wait_time = between(2, 5)
    
    def on_start(self):
        """Login first"""
        response = self.client.post("/api/auth/login", json={
            "email": "test@ia2good.com",
            "password": "testpassword123"
        })
        if response.status_code == 200:
            self.token = response.json().get("access_token")
            self.headers = {"Authorization": f"Bearer {self.token}"}
        else:
            self.headers = {}
    
    @task
    def upload_file(self):
        """Test file upload"""
        # Create a small test file
        files = {
            'file': ('test.txt', b'This is a test file for load testing', 'text/plain')
        }
        
        self.client.post(
            "/api/storage/upload",
            files=files,
            headers=self.headers
        )


class APIHealthCheck(HttpUser):
    """Test API health and monitoring endpoints"""
    
    wait_time = between(5, 10)
    
    @task
    def health_check(self):
        """Check API health"""
        self.client.get("/health")
    
    @task
    def metrics(self):
        """Get metrics"""
        self.client.get("/metrics")
