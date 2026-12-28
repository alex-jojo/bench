---
name: state-prediction-r08-h01
description: |
  Predicts track map modifications by analyzing inspection pairs through relationship-analyzer to determine relationship types and apply corresponding track edits.
---

# State Prediction R08 H01

## Purpose
Predicts track map modifications by analyzing inspection pairs through relationship-analyzer to determine relationship types and apply corresponding track edits.

## When to Use
When analyzing inspection pairs to determine track edits based on pre-press relationships.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state

## Workflow
1. Identify the inspection pair and its pre-press relationship.
2. [reuse skill: relationship-analyzer | when: inspection pair | provides: pre-press relationship]
3. Apply the track edit based on the returned relationship type:
   - Direct: Remove the track between stations.
   - Indirect: Remove the track if it exists; add it if it doesn't.
   - Disconnected: Add the track between stations.
4. Update the track map accordingly.

## Verification
Confirm the track is modified according to the relationship type returned by relationship-analyzer. Validate the edit against the inspection pair's classification.

## Constraints / Guardrails
- Only applies to inspection pairs with defined pre-press relationships.
- Preserves other track modifications from other inspection pairs.
- Assumes relationship-analyzer correctly identifies relationship types.

## Output
Track map updated with edits based on the inspection pair's pre-press relationship and relationship-analyzer's analysis.
