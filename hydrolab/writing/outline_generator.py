"""Generate paper outlines from research topics."""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Section:
    """A paper section."""

    title: str
    description: str
    subsections: List[str] = field(default_factory=list)


# Template sections for water engineering research papers.
_WATER_ENGINEERING_TEMPLATES = {
    "default": [
        Section(
            title="Introduction",
            description="Research background, problem statement, and objectives",
            subsections=["Research Background", "Problem Statement", "Objectives"],
        ),
        Section(
            title="Literature Review",
            description="Review of existing research and knowledge gaps",
            subsections=["Previous Studies", "Knowledge Gaps", "Theoretical Framework"],
        ),
        Section(
            title="Methodology",
            description="Research methods, data collection, and analysis approach",
            subsections=["Study Area", "Data Collection", "Analysis Methods"],
        ),
        Section(
            title="Results and Discussion",
            description="Presentation and interpretation of findings",
            subsections=["Key Findings", "Comparison with Previous Studies", "Implications"],
        ),
        Section(
            title="Conclusions",
            description="Summary of findings and future research directions",
            subsections=["Main Conclusions", "Limitations", "Future Work"],
        ),
    ],
    "hydraulic": [
        Section(
            title="Introduction",
            description="Background on hydraulic engineering challenge",
            subsections=["Engineering Context", "Research Motivation", "Objectives"],
        ),
        Section(
            title="Theoretical Background",
            description="Hydraulic theory and governing equations",
            subsections=["Governing Equations", "Boundary Conditions", "Numerical Methods"],
        ),
        Section(
            title="Model Setup",
            description="Numerical model configuration and calibration",
            subsections=["Model Domain", "Mesh Generation", "Calibration and Validation"],
        ),
        Section(
            title="Results",
            description="Simulation results and analysis",
            subsections=["Flow Field Analysis", "Parameter Sensitivity", "Scenario Comparison"],
        ),
        Section(
            title="Conclusions and Recommendations",
            description="Engineering conclusions and practical recommendations",
            subsections=["Key Findings", "Engineering Recommendations", "Future Research"],
        ),
    ],
}

_TOPIC_KEYWORDS = {
    "hydraulic": ["hydraulic", "flow", "pipe", "channel", "dam", "flood"],
    "default": [],
}


class OutlineGenerator:
    """Generate paper outlines from research topics."""

    def generate(
        self, topic: str, n_sections: int = 5, template: Optional[str] = None
    ) -> List[Section]:
        """Generate a paper outline for a given topic.

        Args:
            topic: Research topic description.
            n_sections: Desired number of sections.
            template: Optional template name ('default', 'hydraulic').

        Returns:
            List of Section objects forming the outline.
        """
        if template is None:
            template = self._detect_template(topic)

        sections = list(_WATER_ENGINEERING_TEMPLATES.get(template, _WATER_ENGINEERING_TEMPLATES["default"]))

        # Customize section descriptions with topic
        customized = []
        for section in sections[:n_sections]:
            customized.append(
                Section(
                    title=section.title,
                    description=f"{section.description} - focusing on: {topic}",
                    subsections=list(section.subsections),
                )
            )
        return customized

    def _detect_template(self, topic: str) -> str:
        """Detect the best template based on topic keywords."""
        topic_lower = topic.lower()
        for tpl_name, keywords in _TOPIC_KEYWORDS.items():
            if any(kw in topic_lower for kw in keywords):
                return tpl_name
        return "default"

    def list_templates(self) -> List[str]:
        """Return available template names."""
        return list(_WATER_ENGINEERING_TEMPLATES.keys())
