---
name: state-prediction-r12-h11
description: |
  Predicts track map changes based on pre-press relationships for inspection pairs using a reusable track-edit rule.
---

# State Prediction - H11

## Purpose
Predicts track modifications for inspection pairs (AB, CD, BE) based on pre-press connectivity states using a standardized rule-based approach.

## When to Use
When analyzing button press effects on track connectivity for inspection pairs (AB, CD, BE) and needing to apply relationship-driven track edits.

## Inputs / Expected Context
- Inspection pair (AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. For each inspection pair (AB, CD, BE):
   [reuse skill: button-press-track-edit | when: pre-press relationship | provides: track edit based on relationship]
2. Apply the returned track edit to the current map state.
3. Verify the updated map reflects the desired connectivity after the edit.

## Verification
Check if the track map state matches expected connectivity patterns after applying the relationship-driven edit.

## Constraints / Guardrails
- Edits must follow the pre-press relationship rules defined in the reused skill.
- No additional factors (e.g., other tracks) should influence the edit decision.
- The edit must target a track directly or indirectly connecting the inspection pair stations.

## Output
Modified track map state with edits applied based on the pre-press relationship of the inspection pair.
