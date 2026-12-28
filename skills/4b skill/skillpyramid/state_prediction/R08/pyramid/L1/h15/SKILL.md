---
name: state-prediction-r08-h15
description: |
  Determines the track map after pressing K3 by leveraging relationship-analyzer to handle BE inspection pair logic.
---

# State Prediction for K3

## Purpose
Evaluates the track map after pressing K3 by delegating relationship analysis and track edit application to relationship-analyzer for the inspection pair BE.

## When to Use
When analyzing the track map after a single button press (K3) for the inspection pair BE.

## Inputs / Expected Context
- Inspection pair BE
- Pre-press track map state (e.g., AD, BD, CE)

## Workflow
1. [reuse skill: relationship-analyzer | when: BE | provides: apply edit for K3]
2. Update the track map based on the edit result from relationship-analyzer.

## Verification
Confirm the track map reflects the edit (removal of BE if direct, addition of BE if disconnected) as determined by relationship-analyzer.

## Constraints / Guardrails
- Only applies to the inspection pair BE and K3.
- Assumes the track exists in the pre-press state when using remove-direct-track.
- Accounts for context-dependent edits (e.g., budget constraints).

## Output
Track map after pressing K3, with BE either removed (if direct) or added (if disconnected).
