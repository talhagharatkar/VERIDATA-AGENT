"""CLI runner for reproducible local benchmarks and comparative ablations."""

from __future__ import annotations

import json

from core.config import get_settings
from evaluation.benchmarks import run_local_benchmark_and_ablations


def main() -> None:
    report = run_local_benchmark_and_ablations(settings=get_settings())
    print(json.dumps(report["metrics"], indent=2))
    print("Ablations:", json.dumps(report["ablation_experiments"], indent=2))
    print("External:", json.dumps(report["external_benchmarks"], indent=2))


if __name__ == "__main__":
    main()
