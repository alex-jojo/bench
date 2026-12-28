---
name: state-prediction-r08-h16
description: |
  Predicts track modifications for button presses by analyzing inspection pairs through a dedicated relationship evaluator.
---

# State Prediction - H16

## Purpose
Predicts track modifications for button presses by analyzing inspection pairs through a dedicated relationship evaluator.

## When to Use
When analyzing button presses for stations A-E and determining track additions/removals based on pre-press relationships.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state
- Button action (add/remove)

## Workflow
1. Analyze inspection pair (e.g., K1: AB, K2: CD, K3: BE).
2. For each inspection pair:
   - [reuse skill: relationship-analyzer | when: <inspection pair> | provides: determine relationship and apply edit]
   - Apply the edit rule based on the returned relationship type.
3. Update track map with changes.
4. Verify if goal tracks (AB, AC, AD, CD) are achieved within action limits.

## Verification
Confirm tracks are added/removed according to the relationship analysis and check if goal tracks are reached within action limits.

## Constraints / Guardrails
- Only applies to direct relationships for track removal.
- Assumes the track exists in the pre-press state for direct relationships.
- Preserves other track modifications from other inspection pairs.

## Output
Track map updates and success/failure status based on action budget.
