# Feature Spec: Frontend Authentication Flow

## 1. Purpose
This document specifies the step-by-step user flow and client-side logic for authentication. It connects the UI components from `@specs/ui/authentication.md` to the application's state management and routing.

## 2. User Stories
- As a user, I want my login status to be remembered when I close and reopen my browser.
- As a user, I want to be protected from accessing pages that require a login if I am not authenticated.
- As a user, I want the application to automatically log me out if my session expires.

## 3. Acceptance Criteria

### 3.1. Login Flow
1.  User fills out the login form on the `/login` page.
2.  User clicks the "Sign In" button.
3.  The UI enters a loading state.
4.  The application sends the user's credentials to the authentication service (Better Auth).
5.  **On Success:**
    -   The service returns a JWT.
    -   The JWT MUST be stored securely in the browser (e.g., in an HttpOnly cookie or secure local storage).
    -   The application state is updated to reflect the user is authenticated.
    -   The user is programmatically redirected to the dashboard (`/`).
6.  **On Failure:**
    -   An error message is displayed on the login form.
    -   The UI exits the loading state.
    -   The user remains on the `/login` page.

### 3.2. Signup Flow
- The signup flow follows the same steps as the login flow, but starts from the `/signup` page and uses the registration endpoint. A successful registration should automatically log the user in.

### 3.3. Logout Flow
1.  User clicks the "Logout" button in the navigation bar (`@specs/ui/navigation.md`).
2.  The stored JWT MUST be removed from the browser.
3.  The application state is updated to reflect the user is unauthenticated.
4.  The user is programmatically redirected to the `/login` page.

### 3.4. Route Protection (Guards)
- The main dashboard page (`/`) and any other future protected pages MUST be guarded.
- If an unauthenticated user attempts to access a guarded page, they MUST be immediately redirected to the `/login` page.
- If an authenticated user attempts to access the `/login` or `/signup` pages, they SHOULD be redirected to the dashboard (`/`).

### 3.5. JWT Handling
- On application load, the application MUST check for the presence of a valid JWT.
- If a valid token is found, the user is considered authenticated, and the application state is updated accordingly.
- Every API request to the backend (e.g., fetching tasks) MUST include the JWT in the `Authorization: Bearer <token>` header.
- If an API request returns a `401 Unauthorized` response (indicating an expired or invalid token), the application MUST automatically trigger the logout flow.

## 4. Edge Cases
- **Token expiration:** The app must handle expired tokens gracefully by logging the user out and redirecting them to the login page, as described above.
- **Manual URL navigation:** Route guards must correctly handle users who manually type a protected URL into the address bar.
