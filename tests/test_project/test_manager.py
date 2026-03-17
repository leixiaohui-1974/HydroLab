"""Tests for project manager."""

import pytest

from hydrolab.project.manager import ProjectManager
from hydrolab.project.models import ProjectStatus


class TestProjectManager:
    def test_create_project(self):
        mgr = ProjectManager()
        p = mgr.create("p1", "Water Network Study", "Study of network flows")
        assert p.project_id == "p1"
        assert p.title == "Water Network Study"
        assert p.status == ProjectStatus.PLANNING

    def test_create_duplicate_raises(self):
        mgr = ProjectManager()
        mgr.create("p1", "Project 1", "Desc")
        with pytest.raises(ValueError):
            mgr.create("p1", "Project 1 duplicate", "Desc")

    def test_get_project(self):
        mgr = ProjectManager()
        mgr.create("p1", "Project 1", "Desc")
        p = mgr.get("p1")
        assert p.title == "Project 1"

    def test_get_missing_raises(self):
        mgr = ProjectManager()
        with pytest.raises(KeyError):
            mgr.get("nonexistent")

    def test_list_projects(self):
        mgr = ProjectManager()
        mgr.create("p1", "P1", "D1")
        mgr.create("p2", "P2", "D2")
        assert len(mgr.list_projects()) == 2

    def test_list_by_status(self):
        mgr = ProjectManager()
        mgr.create("p1", "P1", "D1")
        mgr.create("p2", "P2", "D2")
        mgr.update_status("p2", ProjectStatus.IN_PROGRESS)
        assert len(mgr.list_projects(status=ProjectStatus.PLANNING)) == 1
        assert len(mgr.list_projects(status=ProjectStatus.IN_PROGRESS)) == 1

    def test_update_status(self):
        mgr = ProjectManager()
        mgr.create("p1", "P1", "D1")
        mgr.update_status("p1", ProjectStatus.COMPLETED)
        assert mgr.get("p1").status == ProjectStatus.COMPLETED

    def test_add_milestone(self):
        mgr = ProjectManager()
        mgr.create("p1", "P1", "D1")
        ms = mgr.add_milestone("p1", "Data collection", "Collect field data")
        assert ms.name == "Data collection"
        assert not ms.completed
        p = mgr.get("p1")
        assert len(p.milestones) == 1

    def test_delete_project(self):
        mgr = ProjectManager()
        mgr.create("p1", "P1", "D1")
        mgr.delete("p1")
        assert len(mgr.list_projects()) == 0

    def test_delete_missing_raises(self):
        mgr = ProjectManager()
        with pytest.raises(KeyError):
            mgr.delete("nope")

    def test_progress(self):
        mgr = ProjectManager()
        p = mgr.create("p1", "P1", "D1")
        assert p.progress() == 0.0
        m1 = mgr.add_milestone("p1", "M1", "D")
        m2 = mgr.add_milestone("p1", "M2", "D")
        m1.complete()
        assert p.progress() == 0.5
