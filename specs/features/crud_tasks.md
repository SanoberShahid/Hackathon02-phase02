# Feature Spec: Task Management (CRUD)

## 1. Purpose
This document outlines the core feature of the application: allowing authenticated users to perform Create, Read, Update, and Delete (CRUD) operations on their own todo tasks. This feature is the primary interface for user interaction.

## 2. User Stories

- **Create:** As a logged-in user, I want to create a new task with a title so that I can keep track of my responsibilities.
- **Read:** As a logged-in user, I want to view a list of all my tasks so that I know what I need to work on.
- **Update:** As a logged-in user, I want to mark a task as complete or incomplete so that I can track my progress.
- **Delete:** As a logged-in user, I want to delete a task that is no longer relevant so that I can keep my task list clean.

## 3. Acceptance Criteria

### General
- A user MUST be authenticated (i.e., have a valid JWT) to perform any action described below.
- A user MUST ONLY be able to view, create, update, or delete their own tasks.
- Any attempt to access or modify another user's tasks MUST be rejected with an authorization error.
- All operations should provide clear feedback to the user (e.g., success message, loading state, error message).

### Create Task
- The UI MUST provide a form to create a new task.
- The form MUST require a `title` for the task.
- A `description` field should be available but optional.
- Upon successful creation, the new task MUST immediately appear in the user's task list.

### Read Tasks
- On loading the main dashboard, the application MUST fetch and display a list of all tasks belonging to the authenticated user.
- Each task in the list MUST display its `title` and its `completed` status (e.g., via a checkbox).
- If the user has no tasks, a message indicating an empty list should be shown.

### Update Task (Toggle Completion)
- The user MUST be able to change the `completed` status of a task (e.g., by clicking a checkbox next to the task).
- The change in status MUST be persisted to the backend and the UI updated to reflect the new state.

### Delete Task
- The UI MUST provide a way to delete a specific task (e.g., a delete button next to the task).
- Upon successful deletion, the task MUST be permanently removed from the database and disappear from the user's task list in the UI.

## 4. Edge Cases
- **Unauthorized Access:** If a non-authenticated user attempts to access the task page, they should be redirected to a login page.
- **Invalid Data:** The system should handle attempts to create a task with invalid data (e.g., an empty title) gracefully with a clear error message.
- **Network Errors:** The UI should display an appropriate error message if communication with the backend API fails.
