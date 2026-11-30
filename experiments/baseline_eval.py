"""Compatibility import for evaluation.baseline_eval."""
import sys

from evaluation import baseline_eval

if __name__ == "__main__":
    raise SystemExit(baseline_eval.main())

sys.modules[__name__] = baseline_eval
