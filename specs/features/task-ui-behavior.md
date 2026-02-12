# Feature Spec: Task UI Behavior

## 1. Purpose
This document specifies the client-side logic and user interaction flows for task management. It connects the UI components from `@specs/ui/task-components.md` and `@specs/ui/dashboard.md` with the client-side state and API calls.

## 2. User Stories
- As a user, I want the UI to update instantly when I create, update, or delete a task, without needing to manually refresh the page.
- As a user, I want the application to feel fast and responsive.
- As a user, I want visual feedback confirming that my actions were successful.

## 3. Acceptance Criteria

### 3.1. Fetching Tasks
1.  When the dashboard page loads, the application MUST check if the user is authenticated.
2.  If authenticated, it MUST trigger a `GET /api/tasks` request.
3.  While the request is in flight, the UI MUST display the loading state (skeletons) as defined in `@specs/ui/dashboard.md`.
4.  **On Success:**
    -   The fetched tasks are stored in the client-side state.
    -   The UI re-renders to display the list of tasks.
5.  **On Failure:**
    -   The UI displays the error state as defined in `@specs/ui/dashboard.md`.

### 3.2. Creating a Task
1.  User types a title into the create task form and clicks "Add".
2.  The application performs client-side validation (e.g., checks for non-empty title).
3.  It MAY optimistically add the new task to the local state and UI in a temporary "pending" visual state.
4.  A `POST /api/tasks` request is sent with the task data.
5.  **On Success:**
    -   The API returns the newly created task (with its `id`).
    -   The local state is updated with the permanent task data from the response.
    -   The UI reflects the final state of the newly added task.
6.  **On Failure:**
    -   If an optimistic update was performed, it MUST be rolled back.
    -   An error notification is displayed to the user.

### 3.3. Toggling Task Completion
1.  User clicks the checkbox on a task item.
2.  The application MAY optimistically toggle the task's `completed` status in the local state, immediately updating the UI (e.g., adding/removing the `line-through` style).
3.  A `PATCH /api/tasks/{id}/complete` request is sent.
4.  **On Success:**
    -   The optimistic update is confirmed.
5.  **On Failure:**
    -   The optimistic UI change is reverted to its original state.
    -   An error notification is displayed.

### 3.4. Deleting a Task
1.  User clicks the "Delete" button and confirms the action in the dialog.
2.  The application MAY optimistically remove the task from the local state, immediately removing it from the UI.
3.  A `DELETE /api/tasks/{id}` request is sent.
4.  **On Success:**
    -   The optimistic update is confirmed.
5.  **On Failure:**
    -   The deleted task is re-inserted into the local state and UI.
    -   An error notification is displayed.

## 4. State Management Notes
- A client-side state management solution (e.g., React Context, Zustand, Redux) is required to manage the task list, loading states, and error states.
- Optimistic updates are recommended to make the UI feel instantaneous, but they must include robust error handling to revert changes if the API call fails.
