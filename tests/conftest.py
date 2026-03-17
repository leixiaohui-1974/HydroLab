"""Shared test fixtures."""

import os
import pytest

from hydrolab.literature.paper_index import Paper, PaperIndex


SAMPLE_PAPERS_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "data", "sample_papers.json"
)


@pytest.fixture
def sample_paper() -> Paper:
    """A single sample paper."""
    return Paper(
        doi="10.1000/test-001",
        title="Water Flow Simulation in Canal Networks",
        authors=["Wang, X.", "Li, Y."],
        year=2023,
        abstract="This paper presents a numerical simulation approach for water flow in canal networks using finite element methods.",
        keywords=["water flow", "canal", "simulation", "finite element"],
    )


@pytest.fixture
def paper_index() -> PaperIndex:
    """Paper index with sample papers loaded."""
    idx = PaperIndex()
    idx.load_from_json(SAMPLE_PAPERS_PATH)
    return idx


@pytest.fixture
def sample_papers() -> list:
    """Multiple sample papers."""
    return [
        Paper(
            doi="10.1000/test-001",
            title="Hydraulic Modeling of Water Networks",
            authors=["Wang, X."],
            year=2023,
            abstract="Hydraulic modeling approach for complex water distribution networks.",
            keywords=["hydraulic", "modeling", "water network"],
        ),
        Paper(
            doi="10.1000/test-002",
            title="Machine Learning for Water Quality Prediction",
            authors=["Zhang, H.", "Liu, M."],
            year=2024,
            abstract="Application of deep learning for predicting water quality parameters.",
            keywords=["machine learning", "water quality", "prediction"],
        ),
        Paper(
            doi="10.1000/test-003",
            title="Flood Risk Assessment Using Monte Carlo Methods",
            authors=["Li, M.", "Chen, W.", "Zhou, Q."],
            year=2022,
            abstract="Monte Carlo based flood risk assessment for urban drainage systems.",
            keywords=["flood risk", "Monte Carlo", "urban drainage"],
        ),
    ]
