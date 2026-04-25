# Project 3: API Testing with Postman

## Objective

Validate API responses, status codes, error messages, and data consistency for common user flows.

---

## Sample Endpoint: Login

### Request

```http
POST /api/login
Content-Type: application/json
```

### Sample Body

```json
{
  "email": "testuser@example.com",
  "password": "Password123"
}
```

---

## Test Cases

| ID | Scenario | Expected Result |
|---|---|---|
| API-001 | Valid login credentials | 200 OK and token returned |
| API-002 | Invalid password | 401 Unauthorized |
| API-003 | Empty email | Validation error |
| API-004 | Empty password | Validation error |
| API-005 | Invalid email format | Validation error |
| API-006 | Locked/deactivated account | Clear error response |

---

## What I Check

- Correct status code
- Response time
- Response body structure
- Token returned only for valid login
- Sensitive data not exposed
- Error messages are clear
- Backend response matches frontend behavior

---

## Sample Bug Report

### Title
Login API returns unclear error message for invalid credentials

### URL
https://example-api.com/api/login

### Description
When a user enters invalid login details, the API returns a generic error that does not help the frontend display a clear message.

### Steps to Reproduce
1. Open Postman.
2. Send a POST request to `/api/login`.
3. Use a valid email with an incorrect password.
4. Check the response body.

### Expected Result
The API should return a clear error message such as `Invalid email or password`.

### Actual Result
The API returns a generic error response.

### Severity
Medium

### Priority
P2
