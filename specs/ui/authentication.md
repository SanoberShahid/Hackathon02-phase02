# UI Spec: Authentication Pages

## 1. Purpose
This document specifies the UI for user authentication, including the Login and Signup pages. It details the look, feel, and behavior of the forms and states involved in the auth process.

## 2. User Stories
- As a new user, I want to create an account so I can start using the application.
- As an existing user, I want to log in to access my tasks.
- As a user, I want clear feedback if my login or signup attempt fails.
- As a user, I want to be redirected to the main dashboard after a successful login or signup.

## 3. Acceptance Criteria

### 3.1. General
- Both Login and Signup pages MUST be centered within the main layout defined in `@specs/ui/layout.md`.
- The forms MUST be presented in a clean, card-based component with a title (e.g., "Sign In" or "Create Account").

### 3.2. Login Page (`/login`)
- The form MUST contain two fields:
    - `Email` or `Username` (input type `email` or `text`)
    - `Password` (input type `password`)
- A "Sign In" button MUST be present to submit the form.
- A link to the Signup page MUST be provided (e.g., "Don't have an account? Sign Up").

### 3.3. Signup Page (`/signup`)
- The form MUST contain three fields:
    - `Email` or `Username` (input type `email` or `text`)
    - `Password` (input type `password`)
    - `Confirm Password` (input type `password`)
- A "Create Account" button MUST be present to submit the form.
- A link to the Login page MUST be provided (e.g., "Already have an account? Sign In").

### 3.4. Form Behavior
- The submit button on both forms SHOULD be disabled until all required fields are filled.
- Upon submission, the button MUST enter a loading state (e.g., show a spinner) to prevent multiple submissions.
- On successful authentication, the user MUST be redirected to the dashboard page (`/`).
- See flow details in `@specs/features/frontend-auth-flow.md`.

### 3.5. Error Handling
- If the authentication API returns an error, a clear and concise error message MUST be displayed to the user near the form (e.g., "Invalid credentials, please try again.").
- Input fields with invalid data (e.g., mismatched passwords on signup) should be highlighted with a distinct border color.

## 4. Edge Cases
- **Disabled JavaScript:** The application should gracefully inform the user that JavaScript is required.
- **API Unreachable:** If the backend cannot be reached, a generic "Could not connect to server" error should be displayed.

## 5. Responsive Behavior
- The forms must be fully responsive, with inputs and buttons stacking vertically on mobile screens and adapting gracefully to tablet and desktop views.
