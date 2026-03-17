"""MCP server for literature operations."""

from typing import Any, Dict, List, Optional

from hydrolab.literature.citation_manager import CitationManager
from hydrolab.literature.paper_index import Paper, PaperIndex
from hydrolab.literature.search_engine import LiteratureSearch


class LiteratureMCPServer:
    """MCP server exposing literature tools."""

    def __init__(self, index: Optional[PaperIndex] = None) -> None:
        self._index = index or PaperIndex()
        self._search = LiteratureSearch(self._index)
        self._citations = CitationManager()

    def get_tools(self) -> List[Dict[str, Any]]:
        """Return MCP tool definitions."""
        return [
            {
                "name": "search_papers",
                "description": "Search for papers by keyword query",
                "parameters": {
                    "query": {"type": "string", "description": "Search query"},
                    "top_k": {"type": "integer", "description": "Max results", "default": 5},
                },
            },
            {
                "name": "get_citation",
                "description": "Get formatted citation for a paper by DOI",
                "parameters": {
                    "doi": {"type": "string"},
                    "format": {"type": "string", "enum": ["apa", "gbt7714"], "default": "apa"},
                },
            },
            {
                "name": "format_bibliography",
                "description": "Generate bibliography from all cited papers",
                "parameters": {
                    "format": {"type": "string", "enum": ["apa", "gbt7714"], "default": "apa"},
                },
            },
        ]

    def call_tool(self, name: str, arguments: Dict[str, Any]) -> Any:
        """Execute an MCP tool call."""
        if name == "search_papers":
            papers = self._search.search(
                arguments["query"], top_k=arguments.get("top_k", 5)
            )
            return [
                {"doi": p.doi, "title": p.title, "year": p.year, "authors": p.authors}
                for p in papers
            ]

        elif name == "get_citation":
            doi = arguments["doi"]
            paper = self._index.get_paper(doi)
            if not paper:
                return {"error": f"Paper with DOI '{doi}' not found"}
            fmt = arguments.get("format", "apa")
            if fmt == "gbt7714":
                return {"citation": self._citations.format_gbt7714(paper)}
            return {"citation": self._citations.format_apa(paper)}

        elif name == "format_bibliography":
            fmt = arguments.get("format", "apa")
            return {"bibliography": self._citations.generate_bibliography(fmt)}

        return {"error": f"Unknown tool: {name}"}
