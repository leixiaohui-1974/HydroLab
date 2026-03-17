"""Tests for literature search."""

from hydrolab.literature.paper_index import Paper, PaperIndex
from hydrolab.literature.search_engine import LiteratureSearch


class TestPaperIndex:
    def test_add_and_get(self, sample_paper):
        idx = PaperIndex()
        idx.add_paper(sample_paper)
        assert idx.size == 1
        assert idx.get_paper(sample_paper.doi) == sample_paper

    def test_duplicate_add(self, sample_paper):
        idx = PaperIndex()
        idx.add_paper(sample_paper)
        idx.add_paper(sample_paper)
        assert idx.size == 1

    def test_search(self, sample_papers):
        idx = PaperIndex()
        for p in sample_papers:
            idx.add_paper(p)
        results = idx.search("hydraulic modeling")
        assert len(results) > 0
        assert results[0].doi == "10.1000/test-001"

    def test_search_empty_query(self):
        idx = PaperIndex()
        assert idx.search("") == []

    def test_search_no_match(self, sample_paper):
        idx = PaperIndex()
        idx.add_paper(sample_paper)
        results = idx.search("zzzznonexistenttopic")
        assert results == []

    def test_load_from_json(self, paper_index):
        assert paper_index.size == 20

    def test_search_loaded_papers(self, paper_index):
        results = paper_index.search("flood risk urban", top_k=3)
        assert len(results) <= 3
        assert len(results) > 0


class TestLiteratureSearch:
    def test_search(self, paper_index):
        search = LiteratureSearch(paper_index)
        results = search.search("machine learning water")
        assert len(results) > 0

    def test_search_by_author(self, paper_index):
        search = LiteratureSearch(paper_index)
        results = search.search_by_author("Lei, X.")
        assert len(results) >= 1

    def test_search_by_year(self, paper_index):
        search = LiteratureSearch(paper_index)
        results = search.search_by_year("water", 2023, 2024)
        assert all(2023 <= p.year <= 2024 for p in results)
