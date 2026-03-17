"""Citation formatting and bibliography management."""

from typing import Dict, List, Optional

from hydrolab.literature.paper_index import Paper


class CitationManager:
    """Manage and format citations."""

    def __init__(self) -> None:
        self._papers: Dict[str, Paper] = {}

    def add(self, paper: Paper) -> None:
        """Add a paper to the citation list."""
        self._papers[paper.doi] = paper

    def remove(self, doi: str) -> None:
        """Remove a paper from the citation list."""
        if doi in self._papers:
            del self._papers[doi]

    def get(self, doi: str) -> Optional[Paper]:
        """Get a paper by DOI."""
        return self._papers.get(doi)

    @property
    def papers(self) -> List[Paper]:
        """All papers in the citation list."""
        return list(self._papers.values())

    def format_apa(self, paper: Paper) -> str:
        """Format a paper citation in APA style.

        Example: Wang, X., & Li, Y. (2023). Title. Journal, 1(2), 3-4.
        """
        if len(paper.authors) == 1:
            authors_str = paper.authors[0]
        elif len(paper.authors) == 2:
            authors_str = f"{paper.authors[0]}, & {paper.authors[1]}"
        else:
            authors_str = ", ".join(paper.authors[:-1])
            authors_str += f", & {paper.authors[-1]}"
        return f"{authors_str} ({paper.year}). {paper.title}."

    def format_gbt7714(self, paper: Paper) -> str:
        """Format a paper citation in GB/T 7714 style.

        Example: 王晓, 李勇. 标题[J]. 2023.
        """
        authors_str = ", ".join(paper.authors)
        return f"{authors_str}. {paper.title}[J]. {paper.year}."

    def generate_bibliography(self, fmt: str = "apa") -> str:
        """Generate a formatted bibliography of all papers.

        Args:
            fmt: Citation format - 'apa' or 'gbt7714'.

        Returns:
            Formatted bibliography string.
        """
        sorted_papers = sorted(self._papers.values(), key=lambda p: (p.year, p.title))
        formatter = self.format_apa if fmt == "apa" else self.format_gbt7714
        lines = []
        for i, paper in enumerate(sorted_papers, 1):
            lines.append(f"[{i}] {formatter(paper)}")
        return "\n".join(lines)
