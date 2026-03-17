"""Generate section content from outline and data."""

from typing import Dict, List, Optional

from hydrolab.writing.outline_generator import Section


class SectionWriter:
    """Generate section content from an outline and supporting data."""

    def write_section(
        self,
        section: Section,
        data_summary: Optional[str] = None,
        references: Optional[List[str]] = None,
    ) -> str:
        """Generate content for a single section.

        Args:
            section: The section to write.
            data_summary: Optional summary of relevant data/results.
            references: Optional list of reference strings.

        Returns:
            Markdown-formatted section content.
        """
        lines = [f"## {section.title}", "", section.description, ""]

        for sub in section.subsections:
            lines.append(f"### {sub}")
            lines.append("")
            lines.append(f"[Content for {sub} to be developed based on research.]")
            lines.append("")

        if data_summary:
            lines.append("### Data Summary")
            lines.append("")
            lines.append(data_summary)
            lines.append("")

        if references:
            lines.append("### References")
            lines.append("")
            for ref in references:
                lines.append(f"- {ref}")
            lines.append("")

        return "\n".join(lines)

    def write_all(
        self,
        sections: List[Section],
        title: str,
        data_summaries: Optional[Dict[str, str]] = None,
    ) -> str:
        """Generate content for all sections in an outline.

        Args:
            sections: List of outline sections.
            title: Paper title.
            data_summaries: Optional dict mapping section titles to data summaries.

        Returns:
            Full markdown document.
        """
        data_summaries = data_summaries or {}
        parts = [f"# {title}", ""]
        for section in sections:
            summary = data_summaries.get(section.title)
            parts.append(self.write_section(section, data_summary=summary))
        return "\n".join(parts)
