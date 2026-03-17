"""In-memory paper database with TF-IDF search."""

import json
import math
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional


@dataclass
class Paper:
    """A scientific paper."""

    doi: str
    title: str
    authors: List[str]
    year: int
    abstract: str
    keywords: List[str] = field(default_factory=list)


class PaperIndex:
    """In-memory paper database with TF-IDF search."""

    def __init__(self) -> None:
        self._papers: Dict[str, Paper] = {}
        self._tf_cache: Dict[str, Counter] = {}
        self._df: Counter = Counter()
        self._total_docs: int = 0

    def add_paper(self, paper: Paper) -> None:
        """Add a paper to the index."""
        if paper.doi in self._papers:
            return
        self._papers[paper.doi] = paper
        tokens = self._tokenize(paper)
        tf = Counter(tokens)
        self._tf_cache[paper.doi] = tf
        for token in set(tokens):
            self._df[token] += 1
        self._total_docs += 1

    def search(self, query: str, top_k: int = 5) -> List[Paper]:
        """Search papers using TF-IDF scoring.

        Args:
            query: Search query string.
            top_k: Maximum number of results to return.

        Returns:
            List of papers ranked by relevance.
        """
        query_tokens = query.lower().split()
        if not query_tokens or not self._papers:
            return []

        scores: Dict[str, float] = {}
        for doi, tf in self._tf_cache.items():
            score = 0.0
            for token in query_tokens:
                if token in tf:
                    tf_val = tf[token] / sum(tf.values())
                    df_val = self._df.get(token, 0)
                    if df_val > 0:
                        idf_val = math.log(self._total_docs / df_val)
                        score += tf_val * idf_val
            if score > 0:
                scores[doi] = score

        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return [self._papers[doi] for doi, _ in ranked[:top_k]]

    def get_paper(self, doi: str) -> Optional[Paper]:
        """Get a paper by DOI."""
        return self._papers.get(doi)

    def all_papers(self) -> List[Paper]:
        """Return all papers in the index."""
        return list(self._papers.values())

    @property
    def size(self) -> int:
        """Number of papers in the index."""
        return len(self._papers)

    def load_from_json(self, filepath: str) -> int:
        """Load papers from a JSON file.

        Args:
            filepath: Path to JSON file with list of paper dicts.

        Returns:
            Number of papers loaded.
        """
        path = Path(filepath)
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        count = 0
        for item in data:
            paper = Paper(
                doi=item["doi"],
                title=item["title"],
                authors=item["authors"],
                year=item["year"],
                abstract=item["abstract"],
                keywords=item.get("keywords", []),
            )
            self.add_paper(paper)
            count += 1
        return count

    def _tokenize(self, paper: Paper) -> List[str]:
        """Tokenize a paper into searchable terms."""
        text = f"{paper.title} {paper.abstract} {' '.join(paper.keywords)}"
        return text.lower().split()
