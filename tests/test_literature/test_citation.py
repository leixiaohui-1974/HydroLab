"""Tests for citation manager."""

from hydrolab.literature.citation_manager import CitationManager
from hydrolab.literature.paper_index import Paper


class TestCitationManager:
    def test_add_and_get(self, sample_paper):
        cm = CitationManager()
        cm.add(sample_paper)
        assert cm.get(sample_paper.doi) == sample_paper
        assert len(cm.papers) == 1

    def test_remove(self, sample_paper):
        cm = CitationManager()
        cm.add(sample_paper)
        cm.remove(sample_paper.doi)
        assert len(cm.papers) == 0

    def test_format_apa_two_authors(self):
        p = Paper("doi", "Title Here", ["Wang, X.", "Li, Y."], 2023, "Abstract")
        cm = CitationManager()
        result = cm.format_apa(p)
        assert "Wang, X., & Li, Y." in result
        assert "(2023)" in result
        assert "Title Here" in result

    def test_format_apa_single_author(self):
        p = Paper("doi", "Title", ["Wang, X."], 2023, "Abstract")
        cm = CitationManager()
        result = cm.format_apa(p)
        assert result == "Wang, X. (2023). Title."

    def test_format_apa_three_authors(self):
        p = Paper("doi", "Title", ["A", "B", "C"], 2023, "Abstract")
        cm = CitationManager()
        result = cm.format_apa(p)
        assert "A, B, & C" in result

    def test_format_gbt7714(self):
        p = Paper("doi", "Water Flow Study", ["Wang, X.", "Li, Y."], 2023, "Abstract")
        cm = CitationManager()
        result = cm.format_gbt7714(p)
        assert "Wang, X., Li, Y." in result
        assert "[J]" in result
        assert "2023" in result

    def test_generate_bibliography(self, sample_papers):
        cm = CitationManager()
        for p in sample_papers:
            cm.add(p)
        bib = cm.generate_bibliography(fmt="apa")
        assert "[1]" in bib
        assert "[2]" in bib
        assert "[3]" in bib

    def test_generate_bibliography_gbt7714(self, sample_papers):
        cm = CitationManager()
        for p in sample_papers:
            cm.add(p)
        bib = cm.generate_bibliography(fmt="gbt7714")
        assert "[J]" in bib
