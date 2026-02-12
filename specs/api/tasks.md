# API Specification: Tasks

## 1. Purpose
This document defines the RESTful API for managing tasks. It specifies the endpoints, request/response formats, and authentication requirements, adhering strictly to the project's constitution.

## 2. General Requirements
- **Base Path:** All endpoints are prefixed with `/api`.
- **Authentication:** All endpoints described here require a valid JWT to be passed in the `Authorization` header as a Bearer token.
- **Authorization:** The backend MUST determine the user's identity exclusively from the JWT `sub` claim (a string). The `user_id` from the token is used to scope all database queries. Any attempt to access another user's resources will result in a `403 Forbidden` error.

---

## 3. Endpoints

### 3.1. Get All Tasks
- **Endpoint:** `GET /api/tasks`
- **Description:** Retrieves all tasks owned by the authenticated user.
- **Success Response:**
  - **Code:** `200 OK`
  - **Body:**
    ```json
    [
      {
        "id": 1,
        "title": "My first task",
        "description": "An optional description.",
        "completed": false
      }
    ]
    ```

### 3.2. Create a Task
- **Endpoint:** `POST /api/tasks`
- **Description:** Creates a new task for the authenticated user.
- **Request Body:**
  ```json
  {
    "title": "A new task title",
    "description": "Optional details about the task."
  }
  ```
- **Success Response:**
  - **Code:** `201 Created`
  - **Body:** The newly created task object.
    ```json
    {
      "id": 3,
      "title": "A new task title",
      "description": "Optional details about the task.",
      "completed": false
    }
    ```

### 3.3. Update Task Details
- **Endpoint:** `PUT /api/tasks/{id}`
- **Description:** Updates the `title` and/or `description` of a specific task. The user must own the task.
- **URL Parameters:**
  - `id` (integer): The ID of the task to update.
- **Request Body:**
  ```json
  {
    "title": "Updated task title",
    "description": "Updated optional description."
  }
  ```
- **Success Response:**
  - **Code:** `200 OK`
  - **Body:** The updated task object.

### 3.4. Update Task Completion
- **Endpoint:** `PATCH /api/tasks/{id}/complete`
- **Description:** Toggles the `completed` status of a specific task. The user must own the task.
- **URL Parameters:**
  - `id` (integer): The ID of the task to update.
- **Success Response:**
  - **Code:** `200 OK`
  - **Body:** The updated task object.
    ```json
    {
      "id": 1,
      "title": "My first task",
      "description": "An optional description.",
      "completed": true
    }
    ```

### 3.5. Delete a Task
- **Endpoint:** `DELETE /api/tasks/{id}`
- **Description:** Deletes a task. The user must own the task.
- **URL Parameters:**
  - `id` (integer): The ID of the task to delete.
- **Success Response:**
  - **Code:** `204 No Content`
  - **Body:** None.

---

## 4. Error Responses
- **Code:** `401 Unauthorized`
  - **Reason:** The request lacks a valid `Authorization` header with a bearer JWT.
- **Code:** `403 Forbidden`
  - **Reason:** The user identified by the JWT does not own the requested resource (e.g., trying to delete another user's task).
- **Code:** `404 Not Found`
  - **Reason:** The resource (e.g., a task with the specified `id`) does not exist.
- **Code:** `422 Unprocessable Entity`
  - **Reason:** The request body for creating or updating a task is invalid (e.g., missing `title`).
