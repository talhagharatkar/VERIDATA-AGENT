"""CLI runner for the finite adversarial + benign security evaluation suite."""

from __future__ import annotations

import json

from core.config import get_settings
from evaluation.security_eval import run_security_evaluation


def main() -> None:
    report = run_security_evaluation(settings=get_settings())
    print(json.dumps(report["summary"], indent=2))


if __name__ == "__main__":
    main()
