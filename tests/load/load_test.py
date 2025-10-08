"""
Load Testing Script for IA2GOOD Platform
Tests performance under concurrent load using Locust
"""
from locust import HttpUser, task, between, events
import random
import json
from datetime import datetime


class IA2GOODUser(HttpUser):
    """Simulates a user interacting with IA2GOOD module"""
    wait_time = between(1, 3)
    auth_token = None
    
    def on_start(self):
        """Login before starting tests"""
        response = self.client.post("/api/v1/auth/login", json={
            "email": f"loadtest{random.randint(1, 1000)}@example.com",
            "password": "testpassword123"
        })
        if response.status_code == 200:
            self.auth_token = response.json().get("access_token")
    
    @task(3)
    def view_cases(self):
        """View case list"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        self.client.get("/api/v1/ia2good/cases", headers=headers)
    
    @task(2)
    def create_case(self):
        """Create a new case"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        case_data = {
            "title": f"Test Case {random.randint(1000, 9999)}",
            "description": "Load test case description",
            "category": random.choice(["health", "education", "food", "shelter"]),
            "priority": random.choice(["low", "medium", "high"]),
            "location": {
                "latitude": 36.8 + random.uniform(-0.1, 0.1),
                "longitude": 10.1 + random.uniform(-0.1, 0.1)
            }
        }
        self.client.post("/api/v1/ia2good/cases", json=case_data, headers=headers)
    
    @task(1)
    def search_volunteers(self):
        """Search for volunteers"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        self.client.get("/api/v1/ia2good/volunteers", headers=headers)


class MedCareUser(HttpUser):
    """Simulates a user interacting with MedCare module"""
    wait_time = between(2, 4)
    auth_token = None
    
    def on_start(self):
        """Login before starting tests"""
        response = self.client.post("/api/v1/auth/login", json={
            "email": f"patient{random.randint(1, 1000)}@example.com",
            "password": "testpassword123"
        })
        if response.status_code == 200:
            self.auth_token = response.json().get("access_token")
    
    @task(4)
    def analyze_symptoms(self):
        """Analyze symptoms"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        symptoms = {
            "description": random.choice([
                "Headache and fever",
                "Cough and sore throat",
                "Stomach pain and nausea"
            ]),
            "severity": random.randint(3, 8),
            "duration_hours": random.randint(6, 72)
        }
        self.client.post("/api/v1/medcare/symptoms/analyze", json=symptoms, headers=headers)


# Run: locust -f load_test.py --host=http://localhost:8000 --users=100 --spawn-rate=10
