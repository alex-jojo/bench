"""Compatibility import for evaluation.baseline_suites."""
import sys

from evaluation import baseline_suites

sys.modules[__name__] = baseline_suites
