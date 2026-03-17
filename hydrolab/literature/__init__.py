"""Literature management and search."""

from hydrolab.literature.paper_index import Paper, PaperIndex
from hydrolab.literature.search_engine import LiteratureSearch
from hydrolab.literature.citation_manager import CitationManager
from hydrolab.literature.rag_service import LiteratureRAG

__all__ = [
    "Paper",
    "PaperIndex",
    "LiteratureSearch",
    "CitationManager",
    "LiteratureRAG",
]
