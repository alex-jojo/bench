"""Compatibility import for evaluation.baseline_replay."""
import sys

from evaluation import baseline_replay

sys.modules[__name__] = baseline_replay
