"""Shared deterministic email environment for single episodes and instance suites."""
from .dataset import MailDataset, instance_names
from .policy import LABELS, classify
from .scoring import score
from .session import EmailEnvironment, OneStepEmailEnvironment

__all__ = ['MailDataset', 'instance_names', 'LABELS', 'classify', 'score',
           'EmailEnvironment', 'OneStepEmailEnvironment']
