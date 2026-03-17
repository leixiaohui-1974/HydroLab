"""Data loading with validation."""

import csv
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

import numpy as np


class DataValidationError(Exception):
    """Raised when loaded data fails validation."""
    pass


class DataLoader:
    """Load data from CSV, JSON, and Excel formats with validation."""

    def load_csv(
        self,
        filepath: str,
        columns: Optional[List[str]] = None,
        delimiter: str = ",",
    ) -> Dict[str, List[Any]]:
        """Load data from a CSV file.

        Args:
            filepath: Path to CSV file.
            columns: Optional list of column names to load.
            delimiter: CSV delimiter character.

        Returns:
            Dict mapping column names to lists of values.
        """
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {filepath}")

        data: Dict[str, List[Any]] = {}
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=delimiter)
            if reader.fieldnames is None:
                raise DataValidationError("CSV has no header row")

            target_cols = columns if columns else list(reader.fieldnames)
            for col in target_cols:
                data[col] = []

            for row in reader:
                for col in target_cols:
                    val = row.get(col, "")
                    try:
                        data[col].append(float(val))
                    except (ValueError, TypeError):
                        data[col].append(val)

        return data

    def load_json(self, filepath: str) -> Union[List[Dict], Dict]:
        """Load data from a JSON file.

        Args:
            filepath: Path to JSON file.

        Returns:
            Parsed JSON data.
        """
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {filepath}")

        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def validate(
        self,
        data: Dict[str, List[Any]],
        required_columns: Optional[List[str]] = None,
        min_rows: int = 0,
    ) -> bool:
        """Validate loaded data.

        Args:
            data: Column-based data dictionary.
            required_columns: Columns that must be present.
            min_rows: Minimum number of rows required.

        Returns:
            True if valid.

        Raises:
            DataValidationError: If validation fails.
        """
        if required_columns:
            missing = set(required_columns) - set(data.keys())
            if missing:
                raise DataValidationError(
                    f"Missing required columns: {missing}"
                )

        lengths = [len(v) for v in data.values()]
        if lengths and len(set(lengths)) > 1:
            raise DataValidationError(
                f"Inconsistent column lengths: {dict(zip(data.keys(), lengths))}"
            )

        if lengths and lengths[0] < min_rows:
            raise DataValidationError(
                f"Insufficient rows: {lengths[0]} < {min_rows}"
            )

        return True

    def to_numpy(self, data: Dict[str, List[Any]], columns: Optional[List[str]] = None) -> np.ndarray:
        """Convert column data to a numpy array.

        Args:
            data: Column-based data dictionary.
            columns: Columns to include (default: all).

        Returns:
            2D numpy array with columns as specified.
        """
        cols = columns or list(data.keys())
        arrays = [np.asarray(data[col], dtype=float) for col in cols]
        return np.column_stack(arrays)
