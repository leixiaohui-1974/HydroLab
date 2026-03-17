"""Researcher role module for HydroMind integration."""

from dataclasses import dataclass, field
from typing import List


@dataclass
class RoleConfig:
    """Configuration for a HydroMind role."""

    role_id: str
    name_cn: str
    skills: List[str] = field(default_factory=list)
    agents: List[str] = field(default_factory=list)
    mcp_tools: List[str] = field(default_factory=list)


class ResearcherRoleModule:
    """Entry point for the researcher role in HydroMind."""

    def get_role_id(self) -> str:
        return "researcher"

    def get_config(self) -> RoleConfig:
        return RoleConfig(
            role_id="researcher",
            name_cn="科研助理",
            skills=[
                "data_analysis_predict",
                "odd_assessment",
                "control_system_design",
                "full_lifecycle",
            ],
            agents=[
                "analysis_agent",
                "report_agent",
                "handuo_agent",
            ],
            mcp_tools=[
                "search_papers",
                "get_citation",
                "run_experiment",
                "compare_experiments",
            ],
        )
