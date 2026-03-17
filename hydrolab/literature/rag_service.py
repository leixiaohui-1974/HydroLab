"""Literature RAG: retrieve relevant paragraphs for Q&A."""

from typing import Dict, List, Tuple

from hydrolab.literature.paper_index import Paper, PaperIndex


class LiteratureRAG:
    """Retrieve relevant paragraphs from papers for question answering."""

    def __init__(self, index: PaperIndex) -> None:
        self._index = index

    def retrieve(self, question: str, top_k: int = 3) -> List[Dict]:
        """Retrieve relevant paper contexts for a question.

        Args:
            question: The user's question.
            top_k: Number of papers to retrieve.

        Returns:
            List of context dicts with 'paper', 'relevance_text' keys.
        """
        papers = self._index.search(question, top_k=top_k)
        contexts = []
        for paper in papers:
            contexts.append({
                "doi": paper.doi,
                "title": paper.title,
                "year": paper.year,
                "relevance_text": paper.abstract,
            })
        return contexts

    def format_context(self, contexts: List[Dict]) -> str:
        """Format retrieved contexts into a single string for LLM prompting."""
        parts = []
        for i, ctx in enumerate(contexts, 1):
            parts.append(
                f"[{i}] {ctx['title']} ({ctx['year']})\n{ctx['relevance_text']}"
            )
        return "\n\n".join(parts)
