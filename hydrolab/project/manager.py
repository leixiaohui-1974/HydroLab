"""Research project CRUD manager."""

from datetime import datetime
from typing import Dict, List, Optional

from hydrolab.project.models import Milestone, ProjectStatus, ResearchProject


class ProjectManager:
    """Manages research projects with CRUD operations."""

    def __init__(self) -> None:
        self._projects: Dict[str, ResearchProject] = {}

    def create(
        self,
        project_id: str,
        title: str,
        description: str,
        tags: Optional[List[str]] = None,
    ) -> ResearchProject:
        """Create a new research project."""
        if project_id in self._projects:
            raise ValueError(f"Project '{project_id}' already exists")
        project = ResearchProject(
            project_id=project_id,
            title=title,
            description=description,
            tags=tags or [],
        )
        self._projects[project_id] = project
        return project

    def get(self, project_id: str) -> ResearchProject:
        """Get a project by ID."""
        if project_id not in self._projects:
            raise KeyError(f"Project '{project_id}' not found")
        return self._projects[project_id]

    def list_projects(
        self, status: Optional[ProjectStatus] = None
    ) -> List[ResearchProject]:
        """List all projects, optionally filtered by status."""
        projects = list(self._projects.values())
        if status is not None:
            projects = [p for p in projects if p.status == status]
        return projects

    def update_status(
        self, project_id: str, status: ProjectStatus
    ) -> ResearchProject:
        """Update project status."""
        project = self.get(project_id)
        project.status = status
        project.updated_at = datetime.now()
        return project

    def add_milestone(
        self,
        project_id: str,
        name: str,
        description: str,
        due_date: Optional[datetime] = None,
    ) -> Milestone:
        """Add a milestone to a project."""
        project = self.get(project_id)
        milestone = Milestone(name=name, description=description, due_date=due_date)
        project.add_milestone(milestone)
        return milestone

    def delete(self, project_id: str) -> None:
        """Delete a project."""
        if project_id not in self._projects:
            raise KeyError(f"Project '{project_id}' not found")
        del self._projects[project_id]
