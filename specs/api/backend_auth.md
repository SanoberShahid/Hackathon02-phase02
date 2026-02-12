# Backend Authentication API Specification

## Purpose
This document specifies the authentication-related API endpoints for the Todo Full-Stack Web Application backend. It defines the interface contracts for JWT verification and user authentication validation.

## Base Path
```
/api/auth
```

## Authentication Method
All protected endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Common Response Structure

### Success Response
```json
{
  "success": true,
  "data": { /* endpoint-specific data */ }
}
```

### Error Response
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": {}
  }
}
```

## Endpoints

### GET /api/auth/me
Retrieve information about the currently authenticated user based on the JWT token.

#### Headers
| Name | Type | Required | Description |
|------|------|----------|-------------|
| Authorization | string | Yes | Bearer token: "Bearer {jwt_token}" |

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "user_id": "string",
    "username": "string"
  }
}
```

#### Error Responses
- **401 Unauthorized**: Invalid or missing JWT token
- **403 Forbidden**: Token valid but insufficient permissions

#### Example Request
```
GET /api/auth/me
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

#### Example Response
```json
{
  "success": true,
  "data": {
    "user_id": "123e4567-e89b-12d3-a456-426614174000",
    "username": "johndoe"
  }
}
```

### POST /api/auth/verify
Explicitly verify a JWT token and return user information if valid.

#### Request Body
```json
{
  "token": "string"
}
```

#### Request Schema
| Field | Type | Required | Validation |
|-------|------|----------|------------|
| token | string | Yes | JWT token string |

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "valid": true,
    "user_id": "string",
    "username": "string",
    "expires_at": "timestamp"
  }
}
```

#### Error Responses
- **400 Bad Request**: Invalid request body or missing token
- **401 Unauthorized**: Invalid JWT token

#### Example Request
```
POST /api/auth/verify
Content-Type: application/json

{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

#### Example Response
```json
{
  "success": true,
  "data": {
    "valid": true,
    "user_id": "123e4567-e89b-12d3-a456-426614174000",
    "username": "johndoe",
    "expires_at": "2023-12-31T23:59:59Z"
  }
}
```

## Common Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| AUTH_001 | 401 | Missing authorization header |
| AUTH_002 | 401 | Invalid authorization header format |
| AUTH_003 | 401 | Invalid JWT token |
| AUTH_004 | 401 | Expired JWT token |
| AUTH_005 | 401 | JWT token missing required claims |
| AUTH_006 | 403 | Insufficient permissions |
| AUTH_007 | 400 | Malformed request body |
| AUTH_008 | 500 | Internal authentication service error |

## Security Requirements

### SR 1: Token Validation
- All tokens must be validated against the BETTER_AUTH_SECRET
- Token expiration must be checked during validation
- Required claims (user_id, username) must be present
- Signature verification is mandatory

### SR 2: Header Handling
- Authorization header must follow "Bearer {token}" format
- Case-insensitive header name matching
- Proper error response for malformed headers
- No fallback authentication methods

### SR 3: Information Disclosure
- Do not reveal specific reasons for token rejection in error messages
- Generic error messages for security
- Detailed logs kept server-side for debugging
- Prevent timing attacks through consistent response times

## Validation Rules

### VR 1: JWT Format
- Token must have three parts separated by dots
- Header, payload, and signature must be valid base64url encoded strings
- Algorithm must be supported (RS256 or HS256)
- Proper padding and character set compliance

### VR 2: Claims Validation
- Required claims: user_id (string), username (string)
- Optional standard claims: exp (expiration), iat (issued at), nbf (not before)
- Custom claims must not conflict with reserved names
- Claim values must match expected data types

### VR 3: Request Body Validation (for /verify endpoint)
- Token field must be present and non-empty
- Token string must be properly formatted JWT
- Maximum token length validation (e.g., 8192 characters)
- No additional fields allowed in request body

## Rate Limiting
- Authentication endpoints should implement rate limiting
- Limit: 10 requests per minute per IP address
- Exponential backoff after repeated failures
- Temporary lockout after excessive failed attempts

## CORS Policy
- Allow requests from configured frontend origins only
- Include credentials in allowed headers
- Preflight requests should be handled appropriately
- Origin validation to prevent cross-site request forgery

## Logging Requirements
- Log all authentication attempts (success/failure)
- Include timestamp, IP address, and user agent
- Do not log JWT token values
- Flag suspicious authentication patterns