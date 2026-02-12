# Backend Architecture Specification

## Purpose
This document defines the architectural structure and design principles for the backend of the Todo Full-Stack Web Application. It outlines the technology stack, request processing flow, security mechanisms, and integration points with the frontend.

## Technology Stack
- **Framework**: FastAPI (Python)
- **ORM**: SQLModel
- **Database**: PostgreSQL (Neon Serverless)
- **Authentication**: Better Auth (JWT verification via shared secret)
- **Environment**: Serverless deployment ready

## System Components

### 1. Authentication Layer
- JWT verification middleware using BETTER_AUTH_SECRET
- Extracts token from `Authorization: Bearer <token>` header
- Validates token signature and extracts user claims
- Provides user context to downstream handlers

### 2. Database Access Layer
- SQLModel-based ORM for database operations
- Connection pooling with Neon Serverless PostgreSQL
- Transaction management for data consistency
- Query building with automatic ownership filtering

### 3. API Controllers
- RESTful endpoints for task management
- Request validation and response serialization
- Error handling and logging
- Business logic implementation

### 4. Security Layer
- Ownership enforcement for all data access
- Input validation and sanitization
- Rate limiting considerations
- CORS policy enforcement

## Request Lifecycle

### 1. Request Entry Point
1. HTTP request arrives at FastAPI server
2. CORS validation occurs based on configured origins
3. Route matching determines appropriate handler

### 2. Authentication Processing
1. Authentication dependency is injected into protected endpoints
2. JWT token extracted from `Authorization` header
3. Token signature verified using `BETTER_AUTH_SECRET`
4. Claims validated (user_id, username present)
5. User context attached to request for downstream use

### 3. Business Logic Execution
1. Database session established
2. Ownership filters applied to queries based on JWT user_id
3. Business logic executed with validated user context
4. Data transformations applied as needed
5. Response prepared with appropriate serialization

### 4. Response Generation
1. Success response serialized to JSON
2. Error responses formatted according to standard schema
3. HTTP status codes set appropriately
4. Response headers added as needed
5. Database session closed/cleaned up

## Dependency Injection Strategy

### Authentication Dependencies
- FastAPI dependency that handles JWT verification
- Returns validated user object with claims
- Automatically handles 401/403 responses for invalid tokens

### Database Session Dependencies
- FastAPI dependency that provides database session
- Handles connection establishment and cleanup
- Ensures proper transaction boundaries

## Frontend Integration Points

### 1. Authentication Flow
- Frontend manages JWT creation via Better Auth
- Backend receives JWT in Authorization header
- Backend validates JWT using shared secret
- No direct user credential handling by backend

### 2. API Consumption
- RESTful endpoints accessible via standard HTTP methods
- JSON request/response format
- Standard HTTP status codes for success/error conditions
- Consistent error response format

### 3. Session Management
- Stateless authentication via JWT
- No server-side session storage required
- Token expiration handled by Better Auth
- Refresh token mechanism managed by frontend

## Error Handling Architecture

### 1. Error Response Format
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": {}
  }
}
```

### 2. Error Categories
- **Authentication Errors**: 401 Unauthorized
- **Authorization Errors**: 403 Forbidden
- **Validation Errors**: 422 Unprocessable Entity
- **Resource Not Found**: 404 Not Found
- **Server Errors**: 5xx Internal Server Error

### 3. Logging Strategy
- Structured logging for audit trails
- Sensitive information excluded from logs
- Performance monitoring for endpoint response times
- Error aggregation for operational insights

## Security Considerations

### 1. Data Isolation
- Mandatory ownership filtering for all queries
- No cross-user data access permitted
- Database-level constraints as backup to application logic

### 2. Injection Prevention
- SQLModel ORM prevents SQL injection
- Input validation and sanitization
- Parameterized queries for all database operations

### 3. Token Security
- JWT signature verification mandatory
- Short-lived tokens recommended
- Secure transport (HTTPS) required in production

## Scalability Considerations

### 1. Database Scaling
- Neon Serverless provides automatic scaling
- Connection pooling optimizes resource usage
- Read replicas for query distribution (future enhancement)

### 2. Application Scaling
- Stateless design enables horizontal scaling
- Load balancer distributes requests across instances
- Caching layer for frequently accessed data (future enhancement)

### 3. Performance Optimization
- Efficient indexing strategies
- Query optimization and pagination
- Asynchronous processing for long-running operations (future enhancement)

## Production Deployment Considerations

### 1. Environment Configuration
- Secure handling of environment variables
- Secrets management for database credentials and auth secrets
- Health check endpoints for container orchestration

### 2. Monitoring and Observability
- Application performance monitoring
- Infrastructure health monitoring
- Log aggregation and analysis
- Alerting for critical issues

### 3. Backup and Recovery
- Automated database backups via Neon
- Disaster recovery procedures
- Data retention policies

## Integration Patterns

### 1. API Versioning
- Version included in endpoint paths (/api/v1/)
- Backward compatibility maintained during updates
- Deprecation strategy for legacy endpoints

### 2. Cross-Origin Resource Sharing (CORS)
- Configurable origin policies
- Secure credential handling
- Pre-flight request handling

### 3. Rate Limiting
- Per-user rate limiting to prevent abuse
- Distributed rate limiting for scaled deployments
- Graceful degradation during high load

## Future Enhancements
- Real-time notifications via WebSocket
- Advanced analytics and reporting
- Enhanced caching strategies
- Microservice architecture transition
- Advanced search capabilities