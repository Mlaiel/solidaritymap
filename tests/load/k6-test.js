/**
 * K6 Load Testing Script
 * Tests API performance under various load conditions
 */
import http from 'k6/http';
import { check, sleep } from 'k6';
import { Rate, Trend } from 'k6/metrics';

// Custom metrics
const errorRate = new Rate('errors');
const loginDuration = new Trend('login_duration');
const dashboardDuration = new Trend('dashboard_duration');

// Test configuration
export const options = {
  stages: [
    { duration: '1m', target: 50 },   // Ramp up to 50 users
    { duration: '3m', target: 50 },   // Stay at 50 users
    { duration: '1m', target: 100 },  // Ramp up to 100 users
    { duration: '3m', target: 100 },  // Stay at 100 users
    { duration: '1m', target: 200 },  // Spike to 200 users
    { duration: '2m', target: 200 },  // Stay at 200 users
    { duration: '2m', target: 0 },    // Ramp down to 0 users
  ],
  thresholds: {
    http_req_duration: ['p(95)<200'],  // 95% of requests should be below 200ms
    http_req_failed: ['rate<0.01'],     // Error rate should be less than 1%
    errors: ['rate<0.1'],                // Custom error rate < 10%
  },
};

const BASE_URL = __ENV.API_URL || 'http://localhost:8000';

// Test data
const TEST_USER = {
  email: 'loadtest@ia2good.com',
  password: 'LoadTest123!',
};

/**
 * Setup function - runs once per VU
 */
export function setup() {
  // Register a test user if needed
  const registerRes = http.post(`${BASE_URL}/api/auth/register`, JSON.stringify({
    email: TEST_USER.email,
    password: TEST_USER.password,
    full_name: 'Load Test User',
  }), {
    headers: { 'Content-Type': 'application/json' },
  });

  console.log('Setup completed');
  return { apiUrl: BASE_URL };
}

/**
 * Main test function - runs for each VU iteration
 */
export default function (data) {
  // 1. Login
  const loginRes = http.post(`${data.apiUrl}/api/auth/login`, JSON.stringify({
    email: TEST_USER.email,
    password: TEST_USER.password,
  }), {
    headers: { 'Content-Type': 'application/json' },
  });

  const loginSuccess = check(loginRes, {
    'login status is 200': (r) => r.status === 200,
    'login has token': (r) => r.json('access_token') !== undefined,
  });

  errorRate.add(!loginSuccess);
  loginDuration.add(loginRes.timings.duration);

  if (!loginSuccess) {
    console.log('Login failed, skipping iteration');
    return;
  }

  const token = loginRes.json('access_token');
  const authHeaders = {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${token}`,
  };

  sleep(1);

  // 2. View Dashboard
  const dashboardRes = http.get(`${data.apiUrl}/api/dashboard`, {
    headers: authHeaders,
  });

  check(dashboardRes, {
    'dashboard status is 200': (r) => r.status === 200,
  });
  dashboardDuration.add(dashboardRes.timings.duration);

  sleep(1);

  // 3. List Cases
  const casesRes = http.get(`${data.apiUrl}/api/ia2good/cases`, {
    headers: authHeaders,
  });

  check(casesRes, {
    'cases list status is 200': (r) => r.status === 200,
    'cases list has data': (r) => r.json('data') !== undefined,
  });

  sleep(1);

  // 4. Get User Profile
  const profileRes = http.get(`${data.apiUrl}/api/users/me`, {
    headers: authHeaders,
  });

  check(profileRes, {
    'profile status is 200': (r) => r.status === 200,
  });

  sleep(1);

  // 5. Get Notifications
  const notificationsRes = http.get(`${data.apiUrl}/api/notifications`, {
    headers: authHeaders,
  });

  check(notificationsRes, {
    'notifications status is 200': (r) => r.status === 200,
  });

  sleep(2);
}

/**
 * Teardown function - runs once at the end
 */
export function teardown(data) {
  console.log('Load test completed');
}
