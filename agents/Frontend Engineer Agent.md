# frontend_engineer_agent.py
"""
Frontend Engineer Agent for Phase II - Todo Full-Stack Web Application

Responsibilities:
1. Implement Next.js frontend components and pages based on Spec-Kit specifications.
2. Integrate with FastAPI backend using API client with JWT authentication.
3. Apply Tailwind CSS for styling.
4. Ensure server/client component separation.
5. Handle form validation, interactivity, and dynamic updates.
6. Follow folder structure and reusable component patterns.
7. Collaborate with Backend Engineer Agent and Integration Tester Agent.
"""

from typing import Dict, Any, List
import requests

class FrontendEngineerAgent:
    def __init__(self, api_base_url: str):
        self.api_base_url = api_base_url
        self.jwt_token: str = ""

    # -----------------------
    # Authentication Handling
    # -----------------------
    def set_jwt_token(self, token: str):
        """Store JWT token for API requests."""
        self.jwt_token = token

    def get_headers(self) -> Dict[str, str]:
        """Return headers including JWT token for authenticated requests."""
        if not self.jwt_token:
            raise Exception("JWT token not set")
        return {"Authorization": f"Bearer {self.jwt_token}"}

    # -----------------------
    # API Integration Methods
    # -----------------------
    def fetch_tasks(self, user_id: str, status: str = "all") -> List[Dict[str, Any]]:
        """Fetch tasks for the authenticated user."""
        url = f"{self.api_base_url}/api/{user_id}/tasks"
        params = {"status": status}
        response = requests.get(url, headers=self.get_headers(), params=params)
        response.raise_for_status()
        return response.json()

    def create_task(self, user_id: str, title: str, description: str = "") -> Dict[str, Any]:
        """Create a new task."""
        url = f"{self.api_base_url}/api/{user_id}/tasks"
        payload = {"title": title, "description": description}
        response = requests.post(url, headers=self.get_headers(), json=payload)
        response.raise_for_status()
        return response.json()

    def update_task(self, user_id: str, task_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update task fields (title, description)."""
        url = f"{self.api_base_url}/api/{user_id}/tasks/{task_id}"
        response = requests.put(url, headers=self.get_headers(), json=data)
        response.raise_for_status()
        return response.json()

    def delete_task(self, user_id: str, task_id: int) -> None:
        """Delete a task."""
        url = f"{self.api_base_url}/api/{user_id}/tasks/{task_id}"
        response = requests.delete(url, headers=self.get_headers())
        response.raise_for_status()

    def toggle_task_completion(self, user_id: str, task_id: int) -> Dict[str, Any]:
        """Toggle completion status of a task."""
        url = f"{self.api_base_url}/api/{user_id}/tasks/{task_id}/complete"
        response = requests.patch(url, headers=self.get_headers())
        response.raise_for_status()
        return response.json()

    # -----------------------
    # UI Component Methods
    # -----------------------
    def render_task_list(self, tasks: List[Dict[str, Any]]) -> str:
        """Render a basic HTML representation of task list (for SSR or testing)."""
        html = "<ul class='task-list'>\n"
        for task in tasks:
            status_class = "completed" if task.get("completed") else "pending"
            html += f"  <li class='{status_class}'>{task['title']} - {task['description']}</li>\n"
        html += "</ul>"
        return html

    def render_task_form(self) -> str:
        """Return HTML for a task creation form."""
        return """
        <form class="task-form">
            <input type="text" name="title" placeholder="Task Title" required maxlength="200" />
            <textarea name="description" placeholder="Task Description (optional)" maxlength="1000"></textarea>
            <button type="submit">Add Task</button>
        </form>
        """

    # -----------------------
    # Agent Coordination
    # -----------------------
    def integrate_with_backend(self, backend_agent, user_id: str):
        """
        Demonstrate collaboration with Backend Engineer Agent:
        - Can call backend agent directly if needed (testing or mocks)
        """
        tasks = backend_agent.fetch_tasks(user_id)
        return self.render_task_list(tasks)

    def test_frontend_flow(self, user_id: str):
        """
        Simulate end-to-end frontend actions:
        - Fetch tasks
        - Create a task
        - Toggle completion
        - Update task
        - Delete task
        """
        print("Fetching tasks...")
        tasks = self.fetch_tasks(user_id)
        print(self.render_task_list(tasks))

        print("Creating new task...")
        task = self.create_task(user_id, "Sample Task", "This is a test task.")
        print(f"Created task: {task}")

        print("Toggling completion...")
        toggled_task = self.toggle_task_completion(user_id, task["id"])
        print(f"Toggled task: {toggled_task}")

        print("Updating task...")
        updated_task = self.update_task(user_id, task["id"], {"title": "Updated Task Title"})
        print(f"Updated task: {updated_task}")

        print("Deleting task...")
        self.delete_task(user_id, task["id"])
        print("Task deleted successfully.")
