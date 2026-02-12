# UI Spec: Navigation

## 1. Purpose
This document specifies the application's navigation components, including the main header/navbar and user session controls.

## 2. User Stories
- As a user, I want to see the application's title so I know what app I'm using.
- As an authenticated user, I want to easily log out of the application.
- As a user on a mobile device, I want a clean, accessible way to access navigation options.

## 3. Acceptance Criteria

### 3.1. Header / Navbar
- A header component MUST be present at the top of the application layout, as defined in `@specs/ui/layout.md`.
- It MUST be visually distinct from the main content, using a background color and soft shadow.
- The header MUST display the application title or logo on the left side (e.g., "TodoApp").
- On the right side, it MUST display user session controls.

### 3.2. User Session Controls
- **Authenticated State:**
    - A "Logout" button MUST be visible.
    - Clicking the "Logout" button MUST initiate the logout flow as defined in `@specs/features/frontend-auth-flow.md`.
- **Unauthenticated State:**
    - The "Logout" button MUST NOT be visible.
    - The header may be simpler, potentially only showing the app title.

## 4. Edge Cases
- **Long Usernames:** If a user's name were to be displayed, the design must handle overflow gracefully (this spec recommends not showing the username to keep it simple).

## 5. Responsive Behavior
- **Desktop:** The header will display the title on the left and the logout button on the right, all horizontally aligned.
- **Mobile:**
    - The header will be more compact.
    - If more navigation items were to be added in the future, a hamburger menu icon would appear on the right.
    - For the current scope, the "Logout" button can remain visible on mobile as it's the only action item.
