# HydroLab 水网实验室

Scientific research platform for water network studies.

## Features

- **Project Management** - Research project CRUD with milestones and status tracking
- **Experiment Engine** - Run experiments, parameter sweeps, and reproducibility management
- **Literature Management** - Paper indexing with TF-IDF search, citation formatting (APA/GB-T7714), RAG retrieval
- **Academic Writing** - Outline generation, section writing, LaTeX export
- **Data Analysis** - Descriptive statistics, correlation, regression, t-tests, visualization configs
- **MCP Servers** - Literature and experiment tools for HydroMind integration

## Installation

```bash
pip install -e ".[dev]"
```

## Usage

```python
from hydrolab.experiment import ExperimentRunner, ExperimentConfig
from hydrolab.literature import PaperIndex, CitationManager
from hydrolab.data_analysis import BasicStats

# Run an experiment
runner = ExperimentRunner()
config = ExperimentConfig(
    name="flow_test",
    parameters={"velocity": 2.0, "depth": 1.5},
    model_fn=my_model,
    metrics=[rmse, mae],
)
result = runner.run(config)

# Search literature
index = PaperIndex()
index.load_from_json("data/sample_papers.json")
papers = index.search("flood risk assessment", top_k=5)

# Statistics
stats = BasicStats()
desc = stats.descriptive([1.2, 3.4, 5.6, 7.8])
```

## Testing

```bash
pytest
```

## License

MIT
