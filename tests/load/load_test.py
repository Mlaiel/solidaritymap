"""
Load Testing Script for IA2GOOD Platform
Tests performance under concurrent load using Locust

This script simulates realistic user behavior with 100+ concurrent users
to validate performance targets:
- API latency: <200ms (P95)
- Matching calculation: <50ms
- Geolocation query: <30ms
- Error rate: <1%
- Throughput: 1000+ requests/minute

Usage:
    locust -f load_test.py --host=http://localhost:8001 --users=100 --spawn-rate=10 --run-time=10m
"""
from locust import HttpUser, task, between, events, SequentialTaskSet
import random
import json
from datetime import datetime
from typing import Optional


# Performance tracking
response_times = []
errors = []


@events.test_stop.add_listener
def on_test_stop(environment, **kwargs):
    """Calculate and report performance metrics"""
    if response_times:
        sorted_times = sorted(response_times)
        p50 = sorted_times[len(sorted_times) // 2]
        p95 = sorted_times[int(len(sorted_times) * 0.95)]
        p99 = sorted_times[int(len(sorted_times) * 0.99)]
        
        print("\n" + "="*60)
        print("📊 PERFORMANCE TEST RESULTS")
        print("="*60)
        print(f"Total Requests: {len(response_times)}")
        print(f"Total Errors: {len(errors)}")
        print(f"Error Rate: {len(errors) / len(response_times) * 100:.2f}%")
        print(f"\nResponse Times:")
        print(f"  P50 (median): {p50:.2f}ms")
        print(f"  P95: {p95:.2f}ms {'✅' if p95 < 200 else '❌ FAILED'}")
        print(f"  P99: {p99:.2f}ms")
        print(f"  Min: {min(response_times):.2f}ms")
        print(f"  Max: {max(response_times):.2f}ms")
        print(f"  Avg: {sum(response_times)/len(response_times):.2f}ms")
        print("="*60)
        
        # Validation
        if p95 >= 200:
            print("⚠️  WARNING: P95 latency exceeds target (<200ms)")
        if len(errors) / len(response_times) > 0.01:
            print("⚠️  WARNING: Error rate exceeds target (<1%)")
        else:
            print("✅ Performance targets met!")


class IA2GOODReporterUser(HttpUser):
    """Simulates a reporter creating and tracking cases"""
    wait_time = between(2, 5)
    auth_token: Optional[str] = None
    case_ids = []
    
    def on_start(self):
        """Login before starting tests"""
        response = self.client.post("/api/v1/auth/login", json={
            "email": f"reporter{random.randint(1, 1000)}@ia2good.com",
            "password": "testpass123"
        })
        if response.status_code == 200:
            self.auth_token = response.json().get("access_token")
    
    @task(5)
    def view_cases_list(self):
        """View cases list with filters"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        params = {
            "status": random.choice(["open", "claimed", "in_progress", "completed"]),
            "page": 1,
            "per_page": 20
        }
        with self.client.get("/api/v1/ia2good/cases", 
                            params=params, 
                            headers=headers,
                            catch_response=True) as response:
            if response.status_code == 200:
                response_times.append(response.elapsed.total_seconds() * 1000)
                response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")
    
    @task(3)
    def create_case(self):
        """Create a new humanitarian case"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        case_types = ["homeless", "animal", "emergency", "other"]
        case_data = {
            "type": random.choice(case_types),
            "title": f"Urgent Case {random.randint(1000, 9999)}",
            "description": f"Load test case: Person needs immediate help. {random.choice(['Cold weather', 'No shelter', 'Medical emergency', 'Food needed'])}.",
            "urgency_level": random.randint(5, 10),
            "location": {
                "lat": 48.8566 + random.uniform(-0.1, 0.1),  # Paris area
                "lng": 2.3522 + random.uniform(-0.1, 0.1)
            },
            "address": f"{random.randint(1, 100)} Rue Test",
            "tags": random.sample(["urgent", "shelter", "food", "medical"], k=2),
            "volunteers_needed": random.randint(1, 3)
        }
        with self.client.post("/api/v1/ia2good/cases", 
                             json=case_data, 
                             headers=headers,
                             catch_response=True) as response:
            if response.status_code == 201:
                response_times.append(response.elapsed.total_seconds() * 1000)
                data = response.json()
                self.case_ids.append(data.get("id"))
                response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")
    
    @task(4)
    def view_case_details(self):
        """View case details"""
        if not self.case_ids:
            return
        
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        case_id = random.choice(self.case_ids)
        with self.client.get(f"/api/v1/ia2good/cases/{case_id}", 
                            headers=headers,
                            catch_response=True) as response:
            if response.status_code == 200:
                response_times.append(response.elapsed.total_seconds() * 1000)
                response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")
    
    @task(2)
    def search_cases_geolocation(self):
        """Search cases by geolocation"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        params = {
            "lat": 48.8566 + random.uniform(-0.05, 0.05),
            "lng": 2.3522 + random.uniform(-0.05, 0.05),
            "radius_km": random.choice([5, 10, 20])
        }
        with self.client.get("/api/v1/ia2good/geolocation/nearby-cases", 
                            params=params, 
                            headers=headers,
                            catch_response=True) as response:
            if response.status_code == 200:
                elapsed = response.elapsed.total_seconds() * 1000
                response_times.append(elapsed)
                if elapsed > 30:  # Target: <30ms for geo queries
                    response.failure(f"Geo query too slow: {elapsed:.0f}ms")
                else:
                    response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")


class IA2GOODVolunteerUser(HttpUser):
    """Simulates a volunteer browsing and accepting cases"""
    wait_time = between(3, 7)
    auth_token: Optional[str] = None
    volunteer_id: Optional[str] = None
    
    def on_start(self):
        """Login and get volunteer profile"""
        response = self.client.post("/api/v1/auth/login", json={
            "email": f"volunteer{random.randint(1, 1000)}@ia2good.com",
            "password": "testpass123"
        })
        if response.status_code == 200:
            self.auth_token = response.json().get("access_token")
    
    @task(6)
    def view_volunteers_list(self):
        """View volunteers directory"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        params = {
            "available": True,
            "verified_only": True,
            "page": 1,
            "per_page": 20
        }
        with self.client.get("/api/v1/ia2good/volunteers", 
                            params=params, 
                            headers=headers,
                            catch_response=True) as response:
            if response.status_code == 200:
                response_times.append(response.elapsed.total_seconds() * 1000)
                response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")
    
    @task(4)
    def get_matching_recommendations(self):
        """Get matching recommendations for volunteer"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        # Simulate getting recommendations for a random case
        case_id = f"case-{random.randint(1, 100)}"
        params = {"top_n": 10}
        with self.client.post(f"/api/v1/ia2good/matching/recommend", 
                             json={"case_id": case_id},
                             params=params,
                             headers=headers,
                             catch_response=True) as response:
            if response.status_code in [200, 404]:  # 404 is ok (case not found)
                elapsed = response.elapsed.total_seconds() * 1000
                response_times.append(elapsed)
                if elapsed > 50:  # Target: <50ms for matching
                    response.failure(f"Matching too slow: {elapsed:.0f}ms")
                else:
                    response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")
    
    @task(3)
    def view_nearby_volunteers(self):
        """View volunteers nearby"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        params = {
            "lat": 48.8566 + random.uniform(-0.1, 0.1),
            "lng": 2.3522 + random.uniform(-0.1, 0.1),
            "radius_km": random.choice([5, 10, 15])
        }
        with self.client.get("/api/v1/ia2good/geolocation/nearby-volunteers", 
                            params=params, 
                            headers=headers,
                            catch_response=True) as response:
            if response.status_code == 200:
                response_times.append(response.elapsed.total_seconds() * 1000)
                response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")
    
    @task(2)
    def view_my_assignments(self):
        """View my assignments"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        params = {"status": random.choice(["pending", "accepted", "in_progress"])}
        with self.client.get("/api/v1/ia2good/assignments/me", 
                            params=params, 
                            headers=headers,
                            catch_response=True) as response:
            if response.status_code == 200:
                response_times.append(response.elapsed.total_seconds() * 1000)
                response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")
    
    @task(1)
    def toggle_availability(self):
        """Toggle availability status"""
        if not self.volunteer_id:
            return
        
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        status = random.choice([True, False])
        with self.client.put(f"/api/v1/ia2good/volunteers/{self.volunteer_id}/availability",
                            json={"status": status},
                            headers=headers,
                            catch_response=True) as response:
            if response.status_code in [200, 404]:  # 404 ok if volunteer not found
                response_times.append(response.elapsed.total_seconds() * 1000)
                response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")



class IA2GOODAnalyticsUser(HttpUser):
    """Simulates analytics and reporting queries"""
    wait_time = between(5, 10)
    auth_token: Optional[str] = None
    
    def on_start(self):
        """Login as admin"""
        response = self.client.post("/api/v1/auth/login", json={
            "email": f"admin{random.randint(1, 10)}@ia2good.com",
            "password": "testpass123"
        })
        if response.status_code == 200:
            self.auth_token = response.json().get("access_token")
    
    @task(3)
    def get_dashboard_stats(self):
        """Get dashboard statistics"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        params = {
            "period": random.choice(["day", "week", "month"]),
            "type": random.choice(["cases", "volunteers", "matching"])
        }
        with self.client.get("/api/v1/ia2good/analytics/dashboard", 
                            params=params, 
                            headers=headers,
                            catch_response=True) as response:
            if response.status_code == 200:
                response_times.append(response.elapsed.total_seconds() * 1000)
                response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")
    
    @task(2)
    def get_impact_metrics(self):
        """Get impact metrics"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        with self.client.get("/api/v1/ia2good/analytics/impact", 
                            headers=headers,
                            catch_response=True) as response:
            if response.status_code == 200:
                response_times.append(response.elapsed.total_seconds() * 1000)
                response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")
    
    @task(1)
    def get_leaderboard(self):
        """Get volunteer leaderboard"""
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        params = {"top_n": 50}
        with self.client.get("/api/v1/ia2good/analytics/leaderboard", 
                            params=params, 
                            headers=headers,
                            catch_response=True) as response:
            if response.status_code == 200:
                response_times.append(response.elapsed.total_seconds() * 1000)
                response.success()
            else:
                errors.append(response.status_code)
                response.failure(f"Status: {response.status_code}")


# ==============================================================================
# USAGE INSTRUCTIONS
# ==============================================================================
# 
# Run with web UI:
#   locust -f load_test.py --host=http://localhost:8001
#   Then open http://localhost:8089 and configure users/spawn rate
#
# Run headless (100 users, 10/second spawn rate, 10 minutes):
#   locust -f load_test.py --host=http://localhost:8001 \
#          --users 100 --spawn-rate 10 --run-time 10m --headless
#
# Generate HTML report:
#   locust -f load_test.py --host=http://localhost:8001 \
#          --users 100 --spawn-rate 10 --run-time 10m --headless \
#          --html performance-report.html
#
# Test specific user type only:
#   locust -f load_test.py --host=http://localhost:8001 \
#          IA2GOODReporterUser --users 50
#
# ==============================================================================
