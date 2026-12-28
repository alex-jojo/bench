---
name: state-prediction-r08-h07
description: |
  Predicts track edits for inspection pairs using relationship analysis and standardized edit rules.
---

# State Prediction for Track Edits

## Purpose
Applies standardized track edit rules to inspection pairs by analyzing their pre-press connectivity.

## When to Use
When determining track modifications for inspection pairs (K1-K3) based on their pre-press connectivity.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state
- Relationship-analyzer skill for relationship analysis

## Workflow
1. For each inspection pair (K1-K3):
   [reuse skill: relationship-analyzer | when: inspection pair is K1-K3 | provides: determine relationship and apply edit]
2. Apply the relationship-analyzer's output to modify the track map:
   - Direct: Remove the track between stations
   - Indirect: Remove track if present; add if absent
   - Disconnected: Add the track between stations
3. Update the track map with the applied edits

## Verification
Confirm the track map reflects the relationship-analyzer's output for each inspection pair.

## Constraints / Guardrails
- Only applies to inspection pairs defined in the mapping
- Preserves other track modifications from other inspection pairs
- Assumes relationship-analyzer provides accurate pre-press relationship analysis

## Output
Updated track map with edits applied based on inspection pair relationships
