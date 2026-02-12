# UI Spec: Responsive Design

## 1. Purpose
This document provides a consolidated overview of the responsive design strategy for the application. It defines the breakpoints and general principles for adapting the UI across different screen sizes, ensuring a seamless experience from mobile to desktop.

## 2. User Stories
- As a user, I want the application to be fully usable and look great on my mobile phone.
- As a user, I want the layout to adapt intelligently when I use a tablet or a large desktop monitor.

## 3. Guiding Principles
- **Mobile-First:** The design and implementation will be approached from a mobile perspective first. This ensures the core functionality is optimized for the most constrained environment.
- **Fluid Layouts:** Use fluid grids and flexible components rather than fixed-width elements.
- **Readable Content:** Ensure text remains readable and interactive elements are appropriately sized on all devices.
- **Progressive Enhancement:** Add complexity and richer interactions (like hover effects) at larger breakpoints.

## 4. Breakpoints
The following standard Tailwind CSS breakpoints will be the basis for the responsive design:
- **`sm` (small):** `640px` (for landscape phones, small tablets)
- **`md` (medium):** `768px` (for tablets)
- **`lg` (large):** `1024px` (for small laptops)
- **`xl` (extra large):** `1280px` (for larger desktops)

## 5. Component-Specific Behavior

### 5.1. Navigation (`@specs/ui/navigation.md`)
- **Mobile (`< md`):** Header is compact. If a menu were needed, a hamburger icon would be used.
- **Desktop (`>= md`):** Header content spreads out horizontally.

### 5.2. Auth Forms (`@specs/ui/authentication.md`)
- **Mobile (`< md`):** The form card takes up most of the screen width.
- **Desktop (`>= md`):** The form card has a fixed max-width and is centered within the main layout container.

### 5.3. Dashboard & Task List (`@specs/ui/dashboard.md`)
- **Mobile (`< md`):**
    - The task creation form, filters, and task list are stacked vertically.
    - Each task item takes the full width of the card.
    - Font sizes are optimized for small screens.
- **Desktop (`>= md`):**
    - The overall vertical stack is maintained but within the wider, centered layout.
    - Increased whitespace around components improves readability.

### 5.4. Task Items (`@specs/ui/task-components.md`)
- **Mobile (`< md`):** Tap targets for checkbox, edit, and delete buttons must be sufficiently large (e.g., 44x44px hitbox). Edit/Delete icons might be visible by default instead of on-hover.
- **Desktop (`>= md`):** Hover effects can be used to reveal action buttons, creating a cleaner default appearance.

## 6. Testing
- Manual testing MUST be performed on all target device sizes (or their emulated equivalents in browser developer tools).
- Automated UI tests (if implemented) should include checks for responsive layout changes.
