"""MCP server for experiment operations."""

from typing import Any, Dict, List, Optional

from hydrolab.experiment.comparator import ExperimentComparator
from hydrolab.experiment.parameter_sweep import ParameterSweep
from hydrolab.experiment.runner import ExperimentConfig, ExperimentRunner


class ExperimentMCPServer:
    """MCP server exposing experiment tools."""

    def __init__(self) -> None:
        self._runner = ExperimentRunner()
        self._sweep = ParameterSweep()

    def get_tools(self) -> List[Dict[str, Any]]:
        """Return MCP tool definitions."""
        return [
            {
                "name": "run_experiment",
                "description": "Run an experiment with given parameters",
                "parameters": {
                    "name": {"type": "string"},
                    "parameters": {"type": "object"},
                },
            },
            {
                "name": "compare_experiments",
                "description": "Compare past experiment results",
                "parameters": {
                    "metric_name": {"type": "string"},
                    "higher_is_better": {"type": "boolean", "default": True},
                },
            },
            {
                "name": "sweep_params",
                "description": "Run parameter sweep over a grid",
                "parameters": {
                    "param_ranges": {"type": "object"},
                },
            },
        ]

    def call_tool(self, name: str, arguments: Dict[str, Any]) -> Any:
        """Execute an MCP tool call."""
        if name == "run_experiment":
            return {
                "status": "ok",
                "message": f"Experiment '{arguments.get('name')}' configured. "
                "Provide model_fn to execute.",
            }

        elif name == "compare_experiments":
            results = self._runner.history
            if not results:
                return {"error": "No experiment results to compare"}
            comparator = ExperimentComparator(results)
            metric = arguments["metric_name"]
            higher = arguments.get("higher_is_better", True)
            report = comparator.compare(metric, higher_is_better=higher)
            return {
                "metric": report.metric_name,
                "best": report.best_experiment,
                "best_value": report.best_value,
                "ranking": report.results,
            }

        elif name == "sweep_params":
            return {
                "status": "ok",
                "message": "Parameter sweep configured. Provide model_fn and metric_fn to execute.",
            }

        return {"error": f"Unknown tool: {name}"}
