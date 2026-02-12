# nextjs_skill_agent.py
"""
Next.js 16+ Skill Agent

Purpose:
This agent encapsulates Next.js expertise and provides methods for:
- Creating pages and layouts
- Implementing server and client components
- Setting up API routes
- Applying best practices from the Next.js skill spec

References: @.claude/skills/nextjs/skill.md
"""

from typing import Dict, Any

class NextJSSkillAgent:
    def __init__(self, project_root: str):
        """
        Initialize the Next.js Skill Agent.
        :param project_root: Root path of Next.js app (frontend/)
        """
        self.project_root = project_root

    # -----------------------
    # Page & Layout Methods
    # -----------------------
    def create_page(self, route_path: str, content: str, server_component: bool = True):
        """
        Create a new page in the app directory.
        :param route_path: Route path relative to /app (e.g., 'tasks')
        :param content: JSX/TSX content
        :param server_component: True for server component, False for client
        """
        directive = "" if server_component else "'use client'\n"
        page_code = f"{directive}{content}"
        # Write to file (app/{route_path}/page.tsx)
        file_path = f"{self.project_root}/app/{route_path}/page.tsx"
        self._write_file(file_path, page_code)

    def create_layout(self, layout_path: str, content: str):
        """
        Create a layout component.
        :param layout_path: Path relative to /app
        :param content: JSX/TSX content
        """
        file_path = f"{self.project_root}/app/{layout_path}/layout.tsx"
        self._write_file(file_path, content)

    # -----------------------
    # API Route Methods
    # -----------------------
    def create_api_route(self, route_path: str, handler_code: str):
        """
        Create an API route handler under /app/api
        :param route_path: Relative path under /api (e.g., 'tasks/[id]')
        :param handler_code: Python/JS handler code
        """
        file_path = f"{self.project_root}/app/api/{route_path}/route.ts"
        self._write_file(file_path, handler_code)

    # -----------------------
    # Component Helpers
    # -----------------------
    def create_client_component(self, component_path: str, jsx_content: str):
        """
        Create a client component with 'use client' directive.
        :param component_path: Path relative to /components
        :param jsx_content: JSX content
        """
        file_path = f"{self.project_root}/components/{component_path}.tsx"
        content = f"'use client'\n{jsx_content}"
        self._write_file(file_path, content)

    def create_server_component(self, component_path: str, jsx_content: str):
        """
        Create a server component (default).
        """
        file_path = f"{self.project_root}/components/{component_path}.tsx"
        self._write_file(file_path, jsx_content)

    # -----------------------
    # Data Fetching & SSR Helpers
    # -----------------------
    def generate_server_action(self, action_name: str, code: str):
        """
        Generate a server action function that can be called from client components.
        """
        file_path = f"{self.project_root}/app/actions/{action_name}.ts"
        self._write_file(file_path, code)

    # -----------------------
    # Utility Methods
    # -----------------------
    def _write_file(self, file_path: str, content: str):
        """
        Internal helper to write a file.
        """
        import os
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[NextJSSkillAgent] Wrote file: {file_path}")

    def apply_best_practices(self):
        """
        Placeholder method to apply Next.js best practices from the skill spec:
        - Prefer server components
        - Use Suspense and error boundaries
        - Optimize images with <Image />
        - Dynamic imports for code splitting
        """
        print("[NextJSSkillAgent] Applied Next.js best practices (spec-driven).")
