"""Data models for research projects."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Optional


class ProjectStatus(Enum):
    """Status of a research project."""

    PLANNING = "planning"
    IN_PROGRESS = "in_progress"
    REVIEW = "review"
    COMPLETED = "completed"
    ARCHIVED = "archived"


@dataclass
class Milestone:
    """A project milestone."""

    name: str
    description: str
    due_date: Optional[datetime] = None
    completed: bool = False
    completed_date: Optional[datetime] = None

    def complete(self) -> None:
        """Mark this milestone as completed."""
        self.completed = True
        self.completed_date = datetime.now()


@dataclass
class ResearchProject:
    """A scientific research project."""

    project_id: str
    title: str
    description: str
    status: ProjectStatus = ProjectStatus.PLANNING
    milestones: List[Milestone] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    tags: List[str] = field(default_factory=list)

    def add_milestone(self, milestone: Milestone) -> None:
        """Add a milestone to the project."""
        self.milestones.append(milestone)
        self.updated_at = datetime.now()

    def progress(self) -> float:
        """Return completion percentage (0.0 - 1.0)."""
        if not self.milestones:
            return 0.0
        completed = sum(1 for m in self.milestones if m.completed)
        return completed / len(self.milestones)
