# UI Spec: Task Dashboard

## 1. Purpose
This document specifies the UI for the main Task Dashboard, which is the primary interface for users to view and manage their tasks.

## 2. User Stories
- As a user, I want to see all my tasks in a clean list when I log in.
- As a user, I want to filter my tasks to see only what's active or what I've completed.
- As a user, I want to see a helpful message if I don't have any tasks yet.
- As a user, I want to see a loading indicator while my tasks are being fetched.

## 3. Acceptance Criteria

### 3.1. Layout
- The dashboard is the main page (`/`) for authenticated users.
- It MUST be displayed within the main layout from `@specs/ui/layout.md`.
- The layout consists of three primary sections, stacked vertically:
    1.  **Task Creation Form:** See `@specs/ui/task-components.md`.
    2.  **Filter Tabs:** A component to filter the task list.
    3.  **Task List:** The area where tasks are displayed. See `@specs/ui/task-components.md`.

### 3.2. Filter Tabs
- A set of tabs or buttons MUST be present to filter the task list.
- The filter options are: "All", "Active", "Completed".
- The currently active filter MUST be visually distinct (e.g., different background color, border).
- Clicking a filter MUST update the visible tasks in the list without a full page reload.

### 3.3. States
- **Loading State:**
    - On initial load, the task list area MUST display loading skeletons.
    - Skeletons should mimic the layout of a task item (e.g., a gray box for the checkbox, a gray bar for the text). This provides a better user experience than a generic spinner.
- **Empty State:**
    - If the user has no tasks (or no tasks matching the current filter), a message MUST be displayed.
    - The message should be encouraging and guide the user to action (e.g., "No tasks here. Add one to get started!").
- **Error State:**
    - If the API call to fetch tasks fails, a clear error message MUST be displayed in the task list area (e.g., "Could not load tasks. Please refresh the page.").

## 4. Edge Cases
- **A large number of tasks:** The list should scroll smoothly within its container. Pagination or virtual scrolling could be considered in a future phase if performance degrades.

## 5. Responsive Behavior
- **Mobile:** Filters, create form, and task list are stacked vertically and take up the full available width.
- **Desktop:** The layout remains vertically stacked but within the centered, max-width container. The filter tabs may align horizontally with a "Create Task" button if the design allows.