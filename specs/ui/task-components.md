# UI Spec: Task Components

## 1. Purpose
This document specifies the individual UI components used for creating, displaying, and interacting with tasks on the dashboard.

## 2. User Stories
- As a user, I want a simple form to type in a new task and add it to my list.
- As a user, I want to see each task's title and completion status clearly.
- As a user, I want to easily mark a task as complete or incomplete.
- As a user, I want to edit a task's title.
- As a user, I want a safe way to delete a task.

## 3. Acceptance Criteria

### 3.1. Create Task Form
- The form MUST be displayed prominently on the dashboard, as described in `@specs/ui/dashboard.md`.
- It MUST contain a text input field with a placeholder (e.g., "Add a new task...").
- It MUST contain a submit button labeled "Add" or similar.
- The button MUST be disabled if the input field is empty.
- Submitting the form triggers the task creation flow described in `@specs/features/task-ui-behavior.md`.

### 3.2. Task Item Component
- Each task in the list MUST be rendered as a distinct `Task Item` component.
- The component SHOULD have a card-like design with padding, rounded corners, and a soft shadow on hover to indicate interactivity.
- It MUST contain three elements, horizontally aligned:
    1.  **Checkbox/Switch:** On the left, to toggle the `completed` status.
    2.  **Task Title:** In the center. The text MUST have a `line-through` decoration when the task is completed.
    3.  **Action Buttons:** On the right, for Edit and Delete. These may appear on hover to reduce clutter.

### 3.3. Edit Task UI
- Clicking the "Edit" button on a `Task Item` MUST make the title editable.
- This can be achieved via:
    - **Modal:** A dialog box opens with an input field pre-filled with the current title. "Save" and "Cancel" buttons are present.
    - **Inline Edit:** The task title text is replaced with a text input field directly in the list. Focus is automatically placed in the input. Pressing `Enter` saves, and `Escape` cancels.
- The inline edit approach is preferred for a smoother UX.

### 3.4. Delete Task Confirmation
- Clicking the "Delete" button MUST NOT delete the task immediately.
- A confirmation dialog (e.g., a modal or a browser `confirm()`) MUST be shown to the user.
- The dialog MUST ask for confirmation (e.g., "Are you sure you want to delete this task?").
- Only after the user confirms should the delete action proceed.

## 4. Edge Cases
- **Long Task Titles:** The text must wrap gracefully within the `Task Item` component and not overflow or break the layout.

## 5. Responsive Behavior
- **Mobile:** Action buttons (Edit/Delete) must be large enough to be easily tapped. The overall component will span the width of its container.
- **Desktop:** Hover effects for action buttons are more prominent.
