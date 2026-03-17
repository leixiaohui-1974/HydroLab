"""Reproducibility management: seeds, config hashing, checkpoints."""

import hashlib
import json
import os
from pathlib import Path
from typing import Any, Dict, Optional

import numpy as np


class ReproducibilityManager:
    """Manage reproducibility for experiments."""

    def __init__(self, checkpoint_dir: Optional[str] = None) -> None:
        self._checkpoint_dir = Path(checkpoint_dir or ".hydrolab_checkpoints")

    def set_seed(self, seed: int) -> None:
        """Set numpy random seed for reproducibility."""
        np.random.seed(seed)

    def hash_config(self, config: Dict[str, Any]) -> str:
        """Compute SHA256 hash of a configuration dict.

        Args:
            config: Configuration dictionary (must be JSON-serializable).

        Returns:
            Hex-encoded SHA256 hash string.
        """
        serialized = json.dumps(config, sort_keys=True, default=str)
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    def save_checkpoint(
        self, experiment_id: str, state: Dict[str, Any]
    ) -> Path:
        """Save experiment state to a checkpoint file.

        Args:
            experiment_id: Unique experiment identifier.
            state: State dictionary (must be JSON-serializable).

        Returns:
            Path to the saved checkpoint file.
        """
        self._checkpoint_dir.mkdir(parents=True, exist_ok=True)
        filepath = self._checkpoint_dir / f"{experiment_id}.json"
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2, default=str)
        return filepath

    def load_checkpoint(self, experiment_id: str) -> Dict[str, Any]:
        """Load experiment state from a checkpoint file.

        Args:
            experiment_id: Unique experiment identifier.

        Returns:
            State dictionary.

        Raises:
            FileNotFoundError: If checkpoint does not exist.
        """
        filepath = self._checkpoint_dir / f"{experiment_id}.json"
        if not filepath.exists():
            raise FileNotFoundError(
                f"Checkpoint for '{experiment_id}' not found at {filepath}"
            )
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    def list_checkpoints(self) -> list:
        """List all available checkpoint experiment IDs."""
        if not self._checkpoint_dir.exists():
            return []
        return [
            p.stem for p in self._checkpoint_dir.glob("*.json")
        ]
