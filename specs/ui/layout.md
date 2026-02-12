# UI Spec: Main Application Layout

## 1. Purpose
This document specifies the global layout structure for the entire application. It defines the main container, background, and the overall shell within which all other pages and components will be rendered.

## 2. User Stories
- As a user, I want a consistent and predictable layout across all pages so that the application feels cohesive and easy to navigate.
- As a user, I want the application to be visually clean and focused, with my content centered and easy to read.

## 3. Acceptance Criteria

### 3.1. Overall Structure
- The application MUST have a single root layout component.
- The `<body>` tag SHOULD have a soft, neutral background color (e.g., `bg-slate-50` in light mode, `bg-slate-900` in dark mode).
- A main container `<div>` MUST be used to wrap all page content.
- This container MUST be centered horizontally on the page.
- The container MUST have a maximum width (e.g., `max-w-4xl`) to ensure readability on large screens, with horizontal padding (e.g., `px-4` or `px-6`) for smaller screens.

### 3.2. Content Area
- The main content area for pages (like the login form or the task dashboard) will render inside this main container.
- The global navigation, as specified in `@specs/ui/navigation.md`, will be rendered at the top of this container.

## 4. Edge Cases
- **Ultra-wide screens:** The content must remain centered in its max-width container and not stretch unpleasantly.
- **Very small screens:** The horizontal padding must prevent content from touching the screen edges. See `@specs/ui/responsive-design.md`.

## 5. Responsive Behavior
- **Mobile:** The main container should span nearly the full width of the screen, with minimal padding.
- **Tablet:** The container may have slightly more horizontal padding.
- **Desktop:** The container will be constrained by its `max-width`, centering in the viewport.
