# HydroLab 水网实验室

Scientific research platform for water network studies. Part of the HydroMind ecosystem.

## Architecture

- `hydrolab/project/` - Research project management (CRUD, milestones, status)
- `hydrolab/experiment/` - Experiment execution, comparison, parameter sweep, reproducibility
- `hydrolab/literature/` - Paper index with TF-IDF search, citation manager, RAG service
- `hydrolab/writing/` - Outline generator, section writer, LaTeX export
- `hydrolab/data_analysis/` - Statistics (numpy only), visualization configs, data loading
- `hydrolab/mcp_servers/` - MCP tool servers for HydroMind integration
- `hydrolab/role.py` - ResearcherRoleModule entry point for hydromind.roles

## Conventions

- All stats use numpy only (no scipy/sklearn)
- Paper search uses manual TF-IDF with collections.Counter
- Citation formats: APA and GB/T 7714
- Tests use pytest with fixtures in conftest.py
- Entry point: `hydromind.roles` -> `researcher = hydrolab.role:ResearcherRoleModule`

## Dependencies

- Runtime: numpy>=1.24
- Dev: pytest, pytest-cov
- Optional: hydromind-contracts
