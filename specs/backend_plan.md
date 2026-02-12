# Backend Implementation Plan - Todo Full-Stack Web App

## Overview
This document serves as a comprehensive implementation roadmap for developing the backend services of the Todo Full-Stack Web Application. It follows the Spec-Kit Plus methodology and provides a structured, step-by-step approach for engineers to implement the backend according to the completed specifications.

---

## 1️⃣ IMPLEMENTATION PHASE BREAKDOWN

### Phase 1 – Project Setup
**Goals:**
- Initialize Next.js project with TypeScript
- Configure environment variables
- Install and configure required dependencies
- Set up basic folder structure

**Files to Create:**
- `package.json` with all required dependencies
- `.env.local` for environment variables
- `tsconfig.json` with TypeScript configuration
- `next.config.js` with Next.js configuration
- Basic API route structure

**Dependencies:**
- Next.js 14+
- TypeScript
- Prisma ORM
- Better Auth
- Zod
- dotenv

**Risks:**
- Incorrect dependency versions causing conflicts
- Environment variable misconfiguration
- TypeScript compilation errors

**Validation Checklist:**
- [ ] Next.js development server starts successfully
- [ ] TypeScript compiles without errors
- [ ] Environment variables are properly loaded
- [ ] Basic API route responds correctly

### Phase 2 – Database Setup
**Goals:**
- Initialize Prisma ORM
- Define database schema based on specifications
- Create and apply initial migration
- Set up database connection pool

**Files to Create:**
- `prisma/schema.prisma` with User and Task models
- `prisma/migrations/` directory with initial migration
- Database connection utility file

**Dependencies:**
- Prisma CLI
- PostgreSQL driver
- Neon database connection

**Risks:**
- Schema mismatches with specifications
- Migration failures
- Connection pool misconfiguration

**Validation Checklist:**
- [ ] Prisma schema matches specifications
- [ ] Initial migration applies successfully
- [ ] Database connection establishes properly
- [ ] Models can be imported and used in code

### Phase 3 – Authentication Implementation
**Goals:**
- Integrate Better Auth for user management
- Implement JWT verification middleware
- Create authentication endpoints
- Establish session management

**Files to Create:**
- `/lib/auth/index.ts` for auth utilities
- `/middleware.ts` for authentication middleware
- `/app/api/auth/[...auth]/route.ts` for Better Auth routes
- `/lib/auth/jwt.ts` for JWT utilities

**Dependencies:**
- Better Auth
- JWT libraries
- Crypto utilities

**Risks:**
- Security vulnerabilities in token handling
- Improper session management
- Token expiration not handled correctly

**Validation Checklist:**
- [ ] User registration works correctly
- [ ] User login generates valid JWT
- [ ] Protected routes require authentication
- [ ] JWT verification works properly

### Phase 4 – Task CRUD Implementation
**Goals:**
- Implement task creation, retrieval, update, and deletion
- Enforce ownership verification for all operations
- Implement proper error handling for task operations

**Files to Create:**
- `/app/api/tasks/route.ts` for GET and POST operations
- `/app/api/tasks/[id]/route.ts` for PUT, PATCH, DELETE operations
- `/lib/tasks/index.ts` for task business logic
- `/lib/tasks/validation.ts` for task validation schemas

**Dependencies:**
- Prisma client
- Zod validation schemas
- Authentication middleware

**Risks:**
- Ownership not properly enforced
- Race conditions in concurrent operations
- Validation not properly implemented

**Validation Checklist:**
- [ ] Users can create tasks
- [ ] Users can retrieve only their own tasks
- [ ] Users can update only their own tasks
- [ ] Users can delete only their own tasks

### Phase 5 – Middleware & Authorization
**Goals:**
- Implement comprehensive authentication middleware
- Create authorization utilities for ownership verification
- Add request logging and monitoring

**Files to Create:**
- `/middleware.ts` enhanced authentication logic
- `/lib/auth/middleware.ts` for route protection
- `/lib/auth/authorization.ts` for ownership checks

**Dependencies:**
- Next.js middleware
- JWT verification utilities
- Request logging utilities

**Risks:**
- Middleware blocking legitimate requests
- Performance impact from excessive checks
- Authorization bypass vulnerabilities

**Validation Checklist:**
- [ ] Protected routes require valid JWT
- [ ] Unauthorized requests return 401
- [ ] Ownership verification works for all operations
- [ ] Middleware doesn't interfere with public routes

### Phase 6 – Validation & Error Handling
**Goals:**
- Implement comprehensive input validation using Zod
- Create standardized error response format
- Add proper error logging and monitoring

**Files to Create:**
- `/lib/validators/task.ts` for task validation schemas
- `/lib/validators/auth.ts` for auth validation schemas
- `/lib/errors/index.ts` for error handling utilities
- `/lib/utils/response.ts` for standardized responses

**Dependencies:**
- Zod validation library
- Error handling utilities
- Logging framework

**Risks:**
- Inconsistent error responses
- Validation not catching all edge cases
- Sensitive information leaked in errors

**Validation Checklist:**
- [ ] All inputs are properly validated
- [ ] Error responses follow standard format
- [ ] Validation errors return 422 status
- [ ] No sensitive data in error messages

### Phase 7 – Frontend Integration
**Goals:**
- Ensure API endpoints match frontend expectations
- Implement proper CORS handling
- Standardize response formats
- Test integration with existing frontend

**Files to Create:**
- `/middleware.ts` CORS configuration
- `/lib/api/responses.ts` for API response helpers
- Integration test files

**Dependencies:**
- Frontend application
- CORS configuration
- API response utilities

**Risks:**
- CORS misconfiguration blocking requests
- Response format mismatches
- Authentication token handling issues

**Validation Checklist:**
- [ ] Frontend can successfully call backend APIs
- [ ] CORS allows frontend domain
- [ ] Response formats match frontend expectations
- [ ] Authentication tokens are properly handled

### Phase 8 – Testing
**Goals:**
- Create comprehensive test suite
- Test all authentication flows
- Test all task operations
- Test edge cases and error conditions

**Files to Create:**
- `/__tests__/auth.test.ts` for auth tests
- `/__tests__/tasks.test.ts` for task tests
- `/__tests__/integration.test.ts` for integration tests
- Test utilities and fixtures

**Dependencies:**
- Testing framework (Jest/Vitest)
- Test database setup
- Mock utilities

**Risks:**
- Tests not covering all edge cases
- Test database affecting production data
- Performance impact of tests

**Validation Checklist:**
- [ ] All authentication flows tested
- [ ] All task operations tested
- [ ] Edge cases covered in tests
- [ ] Tests pass consistently

### Phase 9 – Production Hardening
**Goals:**
- Optimize for production deployment
- Implement security best practices
- Add monitoring and logging
- Prepare deployment configuration

**Files to Create:**
- Production configuration files
- Security headers configuration
- Monitoring setup files
- Deployment scripts

**Dependencies:**
- Production environment
- Monitoring tools
- Security scanning tools

**Risks:**
- Security vulnerabilities in production
- Performance issues under load
- Misconfigured production environment

**Validation Checklist:**
- [ ] Security scanning passes
- [ ] Performance benchmarks met
- [ ] Production environment configured correctly
- [ ] Monitoring and logging active

---

## 2️⃣ FOLDER STRUCTURE PLAN

```
/todo-backend/
├── /app/
│   ├── /api/
│   │   ├── /auth/
│   │   │   └── [...auth]/route.ts
│   │   ├── /tasks/
│   │   │   ├── route.ts          # GET, POST for tasks
│   │   │   └── [id]/route.ts     # PUT, PATCH, DELETE for specific task
│   │   └── /health/route.ts      # Health check endpoint
│   └── /middleware.ts            # Authentication and CORS middleware
├── /lib/
│   ├── /auth/
│   │   ├── index.ts              # Main auth utilities
│   │   ├── jwt.ts                # JWT verification utilities
│   │   ├── middleware.ts         # Authentication middleware
│   │   └── authorization.ts      # Ownership verification
│   ├── /db/
│   │   └── client.ts             # Prisma client initialization
│   ├── /tasks/
│   │   ├── index.ts              # Task business logic
│   │   └── validation.ts         # Task validation schemas
│   ├── /validators/
│   │   ├── task.ts               # Task Zod schemas
│   │   └── auth.ts               # Auth Zod schemas
│   ├── /errors/
│   │   └── index.ts              # Error handling utilities
│   ├── /utils/
│   │   ├── response.ts           # Standardized response helpers
│   │   └── logger.ts             # Logging utilities
│   └── types.ts                  # Global TypeScript types
├── /prisma/
│   ├── schema.prisma             # Database schema definition
│   └── /migrations/              # Auto-generated migration files
├── /__tests__/
│   ├── /auth/
│   ├── /tasks/
│   └── /integration/
├── .env.local                    # Local environment variables
├── .env.production               # Production environment variables
├── next.config.js                # Next.js configuration
├── tsconfig.json                 # TypeScript configuration
├── package.json                  # Project dependencies
└── README.md                     # Project documentation
```

**Folder Purposes:**
- `/app/` - Next.js App Router structure with API routes
- `/lib/` - Reusable libraries and utilities
- `/prisma/` - Database schema and migrations
- `/__tests__/` - Test files organized by feature
- Root files - Configuration and documentation

---

## 3️⃣ DATABASE IMPLEMENTATION PLAN

### Step 1: Prisma Installation
1. Install Prisma CLI and PostgreSQL adapter:
   ```bash
   npm install prisma @prisma/client
   npm install -D prisma
   ```
2. Initialize Prisma in the project:
   ```bash
   npx prisma init
   ```

### Step 2: Schema Creation
1. Define User model in `prisma/schema.prisma`:
   - UUID primary key
   - Username (unique, non-null)
   - Email (unique, optional)
   - Hashed password (non-null)
   - Timestamps (created_at, updated_at)

2. Define Task model in `prisma/schema.prisma`:
   - UUID primary key
   - Title (varchar 255, non-null)
   - Description (text, optional)
   - Completed (boolean, default false)
   - Owner_id (foreign key to User, cascade delete)
   - Timestamps (created_at, updated_at)

3. Define relationships:
   - User.tasks (one-to-many relationship)
   - Task.owner (many-to-one relationship)

### Step 3: Migration Strategy
1. Create initial migration:
   ```bash
   npx prisma migrate dev --name init
   ```
2. Verify migration applied successfully
3. Generate Prisma client:
   ```bash
   npx prisma generate
   ```

### Step 4: Indexing Plan
1. Create indexes for:
   - User.username (for authentication lookups)
   - User.email (for email-based operations)
   - Task.owner_id (for ownership queries)
   - Task.completed (for filtering)
   - Task.created_at (for chronological operations)
   - Composite index on Task (owner_id, completed) for common queries

### Step 5: Relationship Setup
1. Configure foreign key constraint from Task.owner_id to User.id
2. Set cascade delete behavior
3. Verify relationship queries work correctly

### Step 6: Ownership Enforcement
1. Implement helper functions to verify ownership
2. Create utility functions for user-specific queries
3. Test ownership enforcement with different user contexts

---

## 4️⃣ AUTHENTICATION FLOW PLAN

### Step 1: Better Auth Setup
1. Install Better Auth:
   ```bash
   npm install better-auth
   ```
2. Configure Better Auth with:
   - BETTER_AUTH_SECRET from environment
   - BETTER_AUTH_URL from environment
   - Database adapter for Prisma

### Step 2: JWT Generation
1. Configure Better Auth to generate JWTs
2. Define JWT payload structure:
   - user_id (from User.id)
   - username (from User.username)
   - exp (expiration timestamp)
   - iat (issued at timestamp)

### Step 3: JWT Verification
1. Create JWT verification utility in `/lib/auth/jwt.ts`
2. Implement verification using BETTER_AUTH_SECRET
3. Extract user claims (user_id, username) from valid tokens
4. Handle token expiration and invalid token scenarios

### Step 4: Middleware Protection
1. Implement authentication middleware in `/middleware.ts`
2. Extract JWT from Authorization header
3. Verify token using utility function
4. Attach user context to request for downstream use

### Step 5: Session Handling
1. Configure session management with Better Auth
2. Implement refresh token mechanism if needed
3. Handle session expiration gracefully

### Step 6: Token Expiration Handling
1. Set appropriate token expiration times
2. Implement token refresh endpoints if needed
3. Handle expired token responses consistently

### Step 7: Security Hardening
1. Implement rate limiting for auth endpoints
2. Add CSRF protection
3. Ensure secure cookie handling
4. Implement proper error handling without information disclosure

### Frontend Integration
1. Frontend stores JWT in browser storage
2. Frontend attaches JWT to Authorization header for API calls
3. Frontend handles 401 responses by redirecting to login
4. Frontend implements token refresh if needed

---

## 5️⃣ TASK MANAGEMENT IMPLEMENTATION FLOW

### Step 1: Route Structure
1. Create `/app/api/tasks/route.ts` for GET and POST operations
2. Create `/app/api/tasks/[id]/route.ts` for PUT, PATCH, DELETE operations
3. Implement dynamic route handling for task ID parameter

### Step 2: Controller Logic
1. Implement GET /api/tasks controller:
   - Extract user ID from authenticated context
   - Query tasks filtered by owner_id
   - Apply pagination and filtering options
   - Return tasks with proper response format

2. Implement POST /api/tasks controller:
   - Validate request body using Zod
   - Extract user ID from authenticated context
   - Create task with owner_id from JWT
   - Return created task with proper response format

3. Implement PUT /api/tasks/:id controller:
   - Extract user ID from authenticated context
   - Verify task ownership using owner_id
   - Validate request body using Zod
   - Update task if ownership verified
   - Return updated task with proper response format

4. Implement PATCH /api/tasks/:id/complete controller:
   - Extract user ID from authenticated context
   - Verify task ownership using owner_id
   - Toggle completion status
   - Return updated task with proper response format

5. Implement DELETE /api/tasks/:id controller:
   - Extract user ID from authenticated context
   - Verify task ownership using owner_id
   - Delete task if ownership verified
   - Return success response

### Step 3: Ownership Enforcement Logic
1. Create ownership verification utility in `/lib/auth/authorization.ts`
2. Implement function to check if task belongs to authenticated user
3. Return 404 for tasks that don't belong to user (not 403 to prevent enumeration)
4. Use this utility in all task operations

### Step 4: CRUD Order of Development
1. Implement GET /api/tasks first (retrieval)
2. Implement POST /api/tasks second (creation)
3. Implement PUT /api/tasks/:id third (full update)
4. Implement PATCH /api/tasks/:id/complete fourth (partial update)
5. Implement DELETE /api/tasks/:id fifth (deletion)

### Step 5: Validation Layer (Zod)
1. Create task validation schemas in `/lib/validators/task.ts`:
   - Task creation schema (title required, max 255 chars)
   - Task update schema (all fields optional)
   - Task ID validation schema (UUID format)
2. Apply validation to all request bodies
3. Return 422 for validation errors

### Step 6: Error Handling Strategy
1. Implement centralized error handling
2. Create standard error response format
3. Handle specific error cases:
   - Authentication failures (401)
   - Authorization failures (403)
   - Resource not found (404)
   - Validation errors (422)
   - Server errors (500)
4. Log errors appropriately without exposing sensitive information

---

## 6️⃣ API DEVELOPMENT ORDER

### 1. GET /api/auth/session
**Purpose:** Verify authentication status and get user info
**Development Priority:** Highest
**Dependencies:** Better Auth setup, JWT verification
**Reason:** Needed to verify authentication is working before building other features

### 2. POST /api/tasks
**Purpose:** Create new tasks for authenticated user
**Development Priority:** High
**Dependencies:** Authentication, database models
**Reason:** Core functionality that users need first

### 3. GET /api/tasks
**Purpose:** Retrieve all tasks for authenticated user
**Development Priority:** High
**Dependencies:** Authentication, database models
**Reason:** Essential for viewing tasks

### 4. PUT /api/tasks/:id
**Purpose:** Update specific task for authenticated user
**Development Priority:** Medium
**Dependencies:** Authentication, ownership verification, validation
**Reason:** Important for modifying tasks

### 5. PATCH /api/tasks/:id/complete
**Purpose:** Toggle completion status of specific task
**Development Priority:** Medium
**Dependencies:** Authentication, ownership verification
**Reason:** Common operation for task management

### 6. DELETE /api/tasks/:id
**Purpose:** Delete specific task for authenticated user
**Development Priority:** Medium
**Dependencies:** Authentication, ownership verification
**Reason:** Needed for cleaning up tasks

### 7. POST /api/auth/register (if needed)
**Purpose:** User registration endpoint
**Development Priority:** Low (Better Auth may handle this)
**Dependencies:** Better Auth configuration
**Reason:** May be handled by Better Auth directly

### 8. POST /api/auth/login (if needed)
**Purpose:** User login endpoint
**Development Priority:** Low (Better Auth may handle this)
**Dependencies:** Better Auth configuration
**Reason:** May be handled by Better Auth directly

---

## 7️⃣ FRONTEND INTEGRATION PLAN

### Step 1: JWT Attachment Strategy
1. Frontend receives JWT from Better Auth upon successful login
2. Store JWT in browser's secure storage (localStorage or sessionStorage)
3. For API calls, attach JWT to Authorization header:
   ```
   Authorization: Bearer <jwt_token>
   ```
4. Implement automatic attachment in API client library

### Step 2: Authorization Header Strategy
1. Create API client utility that automatically adds Authorization header
2. Check for stored JWT before each API call
3. If no JWT exists, redirect to login page
4. Handle 401 responses by clearing stored JWT and redirecting to login

### Step 3: CORS Handling
1. Configure CORS in Next.js middleware to allow frontend origin
2. Allow credentials to be included in requests
3. Specify allowed headers including Authorization
4. Test CORS configuration with frontend domain

### Step 4: Error Response Standardization
1. Ensure all backend error responses follow the same format:
   ```json
   {
     "error": {
       "code": "ERROR_CODE",
       "message": "Human-readable message",
       "details": {}
     }
   }
   ```
2. Frontend parses these standardized error responses
3. Display appropriate error messages to users
4. Log technical details for debugging

### Step 5: Response Shape Consistency
1. Ensure all successful responses follow the same format:
   ```json
   {
     "success": true,
     "data": { /* response data */ }
   }
   ```
2. Frontend expects this consistent response shape
3. Handle both success and error responses uniformly
4. Update frontend to parse new response format if needed

### Step 6: Integration Testing
1. Test all API endpoints with frontend
2. Verify JWT handling works correctly
3. Test error scenarios and edge cases
4. Validate response format compatibility

---

## 8️⃣ SECURITY PLAN

### Step 1: Password Hashing Strategy
1. Use bcrypt or argon2 for password hashing
2. Implement proper salt generation
3. Store only hashed passwords in database
4. Verify passwords during authentication without storing plain text

### Step 2: SQL Injection Protection
1. Use Prisma ORM exclusively for database queries
2. Never concatenate user input directly into SQL
3. Use parameterized queries through Prisma
4. Validate and sanitize all inputs before database operations

### Step 3: Rate Limiting Plan
1. Implement rate limiting for authentication endpoints
2. Use external service like Redis for distributed rate limiting
3. Limit requests per IP address or user account
4. Implement exponential backoff after repeated failures

### Step 4: Input Validation Enforcement
1. Use Zod schemas for all request validation
2. Validate data types, lengths, and formats
3. Implement server-side validation even if client-side exists
4. Sanitize inputs to prevent injection attacks

### Step 5: Ownership Verification
1. Verify task ownership for every operation
2. Use user ID from JWT claims, not from request body
3. Return 404 for resources that don't belong to user (not 403)
4. Implement ownership checks at the database query level

### Step 6: Secure Environment Handling
1. Store sensitive data only in environment variables
2. Never commit environment files to version control
3. Use different environment variables for different environments
4. Implement environment validation at startup

### Step 7: Additional Security Measures
1. Implement HTTPS in production
2. Add security headers to responses
3. Protect against common web vulnerabilities (XSS, CSRF, etc.)
4. Regular security audits and dependency updates

---

## 9️⃣ TESTING STRATEGY

### Step 1: Unit Testing
1. Test individual functions in isolation
2. Test validation logic separately
3. Test error handling functions
4. Test utility functions

### Step 2: Integration Testing
1. Test API endpoints end-to-end
2. Test database operations with real database
3. Test authentication flow integration
4. Test ownership enforcement integration

### Step 3: Auth Testing Flow
1. Test successful registration/login
2. Test invalid credentials
3. Test expired token handling
4. Test missing token handling
5. Test malformed token handling

### Step 4: Task Operation Testing
1. Test task creation with valid data
2. Test task creation with invalid data
3. Test task retrieval for authenticated user
4. Test task updates with valid/invalid data
5. Test task deletion
6. Test completion status toggling

### Step 5: Edge Case Testing
1. Test with very large input strings
2. Test with special characters
3. Test with empty strings where not allowed
4. Test with incorrect data types
5. Test boundary values for string lengths

### Step 6: Unauthorized Access Testing
1. Test API endpoints without authentication
2. Test accessing other users' tasks
3. Test modifying other users' tasks
4. Test deleting other users' tasks
5. Verify 401/404 responses as appropriate

### Step 7: Token Expiration Testing
1. Test API calls with expired tokens
2. Test token refresh if implemented
3. Verify proper error responses for expired tokens
4. Test behavior when token expires mid-session

### Step 8: Performance Testing
1. Test response times under normal load
2. Test database query performance
3. Test concurrent user scenarios
4. Test pagination with large datasets

---

## 🔟 DEPLOYMENT PREPARATION PLAN

### Step 1: Environment Configuration
1. Set up production environment variables:
   - NEON_DB_URL for production database
   - BETTER_AUTH_SECRET for production
   - BETTER_AUTH_URL for production domain
2. Configure different environments (dev, staging, prod)
3. Implement environment validation

### Step 2: Production Database Migration
1. Test migrations on staging database first
2. Schedule maintenance window for production migration
3. Backup production database before migration
4. Apply migrations during low-traffic period
5. Verify application functionality after migration

### Step 3: Security Checklist
1. Verify HTTPS is enforced in production
2. Check that sensitive data is not logged
3. Verify authentication is working properly
4. Test that ownership enforcement is functioning
5. Scan for common security vulnerabilities
6. Review all environment variables for exposure risks

### Step 4: Logging Strategy
1. Implement structured logging for production
2. Log important events without sensitive data
3. Set up log aggregation service
4. Configure log retention policies
5. Monitor logs for security events

### Step 5: Monitoring Basics
1. Set up application performance monitoring
2. Monitor API response times
3. Track error rates and patterns
4. Monitor database performance
5. Set up alerts for critical issues
6. Monitor resource utilization

### Step 6: Deployment Configuration
1. Configure build process for production
2. Optimize bundle sizes
3. Set up static asset serving
4. Configure caching headers
5. Set up health check endpoints
6. Implement graceful shutdown procedures

### Step 7: Rollback Plan
1. Document rollback procedures
2. Keep previous version available
3. Test rollback process in staging
4. Have database rollback procedures ready
5. Communicate rollback plan to team