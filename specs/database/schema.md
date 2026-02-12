# Database Schema Specification

## 1. Purpose
This document defines the database schema for the Todo application. The design enforces strict data ownership based on JWT claims. All tables will be managed by the SQLModel ORM.

## 2. Table of Contents
- `@specs/database/schema.md#task-table`

---

### Task Table
**Table Name:** `task`

This table stores the individual todo items created by users. User ownership is determined by the `user_id`, which directly corresponds to the `sub` claim in the user's JWT.

**Columns:**
| Column Name       | Data Type      | Constraints                             | Description                                     |
|-------------------|----------------|-----------------------------------------|-------------------------------------------------|
| `id`              | `Integer`      | **Primary Key**, Auto-incrementing      | Unique identifier for the task.                 |
| `title`           | `String`       | **Required**                            | The main content of the todo item.              |
| `description`     | `String`       | Nullable                                | Optional additional details about the task.     |
| `completed`       | `Boolean`      | **Required**, `DEFAULT false`           | The completion status of the task.              |
| `user_id`         | `String`       | **Required**, Indexed                   | The user's identifier from the JWT `sub` claim. **CRITICAL for data isolation.** |
