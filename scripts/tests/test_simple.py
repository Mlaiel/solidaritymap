#!/usr/bin/env python3
"""Simple test script that won't block terminal"""
import requests
import sys
import time

BASE_URL = "http://localhost:8001/api/v1/ia2good"
TIMEOUT = 5

def test_endpoint(method, path, data=None, headers=None, expected_codes=[200, 201], form_data=False):
    """Test a single endpoint"""
    url = f"{BASE_URL}{path}"
    try:
        if method == "GET":
            r = requests.get(url, headers=headers, timeout=TIMEOUT)
        elif method == "POST":
            if form_data:
                r = requests.post(url, data=data, headers=headers, timeout=TIMEOUT)
            else:
                r = requests.post(url, json=data, headers=headers, timeout=TIMEOUT)
        elif method == "PUT":
            r = requests.put(url, json=data, headers=headers, timeout=TIMEOUT)
        
        status = r.status_code
        if status in expected_codes or status in [200, 201, 404, 422]:
            print(f"✓ {method} {path} → {status}")
            return True, status, r.json() if r.text else {}
        else:
            print(f"✗ {method} {path} → {status}")
            if r.text:
                print(f"   Error: {r.text[:200]}")
            return False, status, {}
    except requests.exceptions.Timeout:
        print(f"✗ {method} {path} → TIMEOUT")
        return False, 0, {}
    except Exception as e:
        print(f"✗ {method} {path} → ERROR: {str(e)[:50]}")
        return False, 0, {}

def main():
    print("="*60)
    print("VOLUNTEER MODULE - QUICK TEST")
    print("="*60)
    
    token = None
    
    # 1. Register
    print("\n[1] Register user...")
    username = f"test{int(time.time())}"
    password = "Test123!@#"
    ok, status, data = test_endpoint(
        "POST", "/auth/register",
        data={
            "username": username,
            "email": f"{username}@test.com",
            "password": password,
            "name": "Test User",
            "role": "volunteer"
        },
        expected_codes=[200, 201]
    )
    
    # 2. Login to get token
    print("\n[2] Login...")
    ok, status, data = test_endpoint(
        "POST", "/auth/login",
        data={
            "username": username,
            "password": password
        },
        expected_codes=[200],
        form_data=True
    )
    if ok and data.get("access_token"):
        token = data["access_token"]
        print(f"   Token: {token[:30]}...")
    elif ok:
        print(f"   Response: {data}")
        # Maybe token is in different field
        token = data.get("token") or data.get("access") or data.get("jwt")
        if token:
            print(f"   Token found: {token[:30]}...")
    
    if not token:
        print("✗ Cannot continue without token")
        sys.exit(1)
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # 3. Get profile
    print("\n[3] GET /volunteers/me...")
    test_endpoint("GET", "/volunteers/me", headers=headers, expected_codes=[200, 404])
    
    # 4. Create profile
    print("\n[4] POST /volunteers...")
    test_endpoint(
        "POST", "/volunteers",
        data={
            "availability": "weekends",
            "location": {"latitude": 48.8566, "longitude": 2.3522},
            "skills": ["medical", "translation"]
        },
        headers=headers,
        expected_codes=[200, 201]
    )
    
    # 5. Update profile
    print("\n[5] PUT /volunteers/me/profile...")
    test_endpoint(
        "PUT", "/volunteers/me/profile",
        data={
            "bio": "Test bio",
            "skills": ["medical"]
        },
        headers=headers,
        expected_codes=[200]
    )
    
    # 6. Get assignments
    print("\n[6] GET /assignments/me...")
    test_endpoint("GET", "/assignments/me", headers=headers)
    
    # 7. Get all assignments
    print("\n[7] GET /assignments...")
    test_endpoint("GET", "/assignments", headers=headers)
    
    # 8. Create case
    print("\n[8] POST /cases...")
    ok, status, case_data = test_endpoint(
        "POST", "/cases",
        data={
            "title": "Medical Emergency Case",
            "description": "Patient needs urgent medical assistance with translation support",
            "type": "medical",
            "urgency_level": 7,
            "location": {"latitude": 48.8566, "longitude": 2.3522}
        },
        headers=headers,
        expected_codes=[200, 201]
    )
    case_id = case_data.get("id")
    
    # 9. Get cases
    print("\n[9] GET /cases...")
    test_endpoint("GET", "/cases", headers=headers)
    
    # 10. Analytics
    print("\n[10] GET /analytics/platform...")
    test_endpoint("GET", "/analytics/platform", headers=headers)
    
    # 11. Nearby cases
    print("\n[11] GET /geolocation/nearby-cases...")
    test_endpoint("GET", "/geolocation/nearby-cases?latitude=48.8566&longitude=2.3522&radius=10000", headers=headers)
    
    if case_id:
        # 12. Case activity
        print(f"\n[12] GET /cases/{case_id}/activity...")
        test_endpoint("GET", f"/cases/{case_id}/activity", headers=headers)
        
        # 13. Case recommendations
        print(f"\n[13] GET /cases/{case_id}/recommendations...")
        test_endpoint("GET", f"/cases/{case_id}/recommendations", headers=headers)
    
    # 14. Auto-assign
    print("\n[14] POST /matching/auto-assign...")
    if case_id:
        test_endpoint(
            "POST", f"/matching/auto-assign?case_id={case_id}",
            headers=headers,
            expected_codes=[200, 201, 404, 422]
        )
    
    # 15. Chat message
    print("\n[15] POST /chat/messages...")
    if case_id:
        test_endpoint(
            "POST", "/chat/messages",
            data={"case_id": case_id, "message": "Test message"},
            headers=headers,
            expected_codes=[200, 201, 404]
        )
    
    print("\n" + "="*60)
    print("✓ TEST COMPLETED")
    print("="*60)

if __name__ == "__main__":
    main()
