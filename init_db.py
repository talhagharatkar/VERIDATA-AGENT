"""Initialize synthetic DuckDB analytical database and generate EDA profile."""

from __future__ import annotations

import json

from analytics.profiler import run_data_profiling
from core.config import PROJECT_ROOT, get_settings
from schema.database_builder import build_synthetic_database
from schema.metric_layer import MetricRegistry


def main() -> None:
    settings = get_settings()
    db_path = build_synthetic_database(settings.resolved_db_path, seed=42, overwrite=True)
    MetricRegistry(config_path=settings.resolved_metrics_config_path)
    profile = run_data_profiling(db_path, output_path=PROJECT_ROOT / "data" / "eda_profile.json")
    print(f"Database initialized at: {db_path}")
    print("Table summary:", json.dumps(profile["table_summary"], indent=2))
    print("Baseline metrics:", json.dumps(profile["baseline_metrics"], indent=2))


if __name__ == "__main__":
    main()
