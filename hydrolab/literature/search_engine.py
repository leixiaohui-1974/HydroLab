"""Literature search engine wrapping PaperIndex."""

from typing import List, Optional

from hydrolab.literature.paper_index import Paper, PaperIndex


class LiteratureSearch:
    """Keyword search over local paper index."""

    def __init__(self, index: Optional[PaperIndex] = None) -> None:
        self._index = index or PaperIndex()

    @property
    def index(self) -> PaperIndex:
        """Access the underlying paper index."""
        return self._index

    def search(self, query: str, top_k: int = 5) -> List[Paper]:
        """Search papers by keyword query.

        Args:
            query: Search query string.
            top_k: Maximum number of results.

        Returns:
            List of matching papers ranked by relevance.
        """
        return self._index.search(query, top_k=top_k)

    def search_by_year(
        self, query: str, year_from: int, year_to: int, top_k: int = 5
    ) -> List[Paper]:
        """Search papers filtered by publication year range."""
        results = self._index.search(query, top_k=top_k * 3)
        filtered = [p for p in results if year_from <= p.year <= year_to]
        return filtered[:top_k]

    def search_by_author(self, author_name: str) -> List[Paper]:
        """Find all papers by a specific author."""
        author_lower = author_name.lower()
        return [
            p
            for p in self._index.all_papers()
            if any(author_lower in a.lower() for a in p.authors)
        ]

    def load_papers(self, filepath: str) -> int:
        """Load papers from a JSON file into the index."""
        return self._index.load_from_json(filepath)
