---
name: state-prediction-r08-h02
description: |
  Predict track map changes after button presses by analyzing inspection pair relationships and applying track edits through relationship-analyzer.
---

# state-prediction-r08-h02

## Purpose
Predict track map changes after button presses by analyzing inspection pair relationships and applying track edits through relationship-analyzer.

## When to Use
When analyzing button actions for stations A-E and determining track modifications based on inspection pair relationships.

## Inputs / Expected Context
- Inspection pair (e.g., K1: AB, K2: CD, K3: BE)
- Pre-press track map state
- Button action (e.g., remove, add)

## Workflow
1. For each inspection pair (K1: AB, K2: CD, K3: BE):
   a. [reuse skill: relationship-analyzer | when: inspection pair | provides: pre-press relationship and track edit]
   b. Apply the track edit rule returned by relationship-analyzer for the inspection pair.

## Verification
Confirm the track modifications align with the inspection pair's pre-press relationship and the applied edit rule.

## Constraints / Guardrails
- Only applies to inspection pairs K1, K2, K3.
- Assumes the track exists in the pre-press state for direct relationships.
- Preserves other track modifications from other inspection pairs.

## Output
Track map updates after applying button actions based on inspection pair relationships.
