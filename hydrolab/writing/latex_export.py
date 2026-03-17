"""Export sections to compilable LaTeX."""

from typing import List

from hydrolab.writing.outline_generator import Section


class LaTeXExporter:
    """Convert sections to LaTeX format."""

    def export(
        self,
        sections: List[Section],
        title: str,
        author: str,
        document_class: str = "article",
    ) -> str:
        """Generate a compilable LaTeX document.

        Args:
            sections: List of sections to include.
            title: Document title.
            author: Document author.
            document_class: LaTeX document class.

        Returns:
            Complete LaTeX source string.
        """
        lines = [
            f"\\documentclass{{{document_class}}}",
            "\\usepackage[utf8]{inputenc}",
            "\\usepackage{amsmath}",
            "\\usepackage{graphicx}",
            "\\usepackage{hyperref}",
            "\\usepackage{booktabs}",
            "",
            f"\\title{{{self._escape(title)}}}",
            f"\\author{{{self._escape(author)}}}",
            "\\date{\\today}",
            "",
            "\\begin{document}",
            "",
            "\\maketitle",
            "",
        ]

        for section in sections:
            lines.append(f"\\section{{{self._escape(section.title)}}}")
            lines.append(self._escape(section.description))
            lines.append("")

            for subsection in section.subsections:
                lines.append(f"\\subsection{{{self._escape(subsection)}}}")
                lines.append(f"% TODO: Content for {self._escape(subsection)}")
                lines.append("")

        lines.append("\\end{document}")
        return "\n".join(lines)

    def _escape(self, text: str) -> str:
        """Escape special LaTeX characters."""
        replacements = {
            "&": "\\&",
            "%": "\\%",
            "$": "\\$",
            "#": "\\#",
            "_": "\\_",
            "{": "\\{",
            "}": "\\}",
            "~": "\\textasciitilde{}",
            "^": "\\textasciicircum{}",
        }
        for char, escaped in replacements.items():
            text = text.replace(char, escaped)
        return text
