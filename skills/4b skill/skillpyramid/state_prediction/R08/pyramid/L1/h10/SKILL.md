---
name: state-prediction-r08-h10
description: |
  Predicts track map modifications for inspection pairs by determining pre-press relationships and applying track edits.
---

# State Prediction - R08 H10

## Purpose
Predicts track map modifications for inspection pairs by determining pre-press relationships and applying track edits based on the relationship type.

## When to Use
When analyzing track map states for inspection pairs (e.g., AB, BE, CD) and determining required edits.

## Inputs / Expected Context
- Inspection pair (e.g., AB, BE, CD)
- Pre-press track map state
- Action type (add/remove track)

## Workflow
1. Check if the inspection pair's stations are directly connected (track present).
2. [reuse skill: relationship-analyzer | when: inspection pair is K1/K2/K3 | provides: determine pre-press relationship and apply track edit]
3. Update the track map accordingly.

## Verification
Confirm the track is modified according to the pre-press relationship and the applied edit rule.

## Constraints / Guardrails
- Only applies to direct relationships for track removal.
- Assumes the track exists in the pre-press state for direct relationships.
- Preserves other track modifications from other inspection pairs.

## Output
Track map modifications based on inspection pair relationships and action requirements.
