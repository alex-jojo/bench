---
name: state-prediction-r12-h19
description: |
  Predicts track map changes based on pre-press relationships for inspection pairs using a reusable track-editing mechanism.
---

# State Prediction - H19

## Purpose
Predicts track modifications for inspection pairs (AB, CD, BE) based on pre-press connectivity states using a standardized editing rule.

## When to Use
When analyzing button press effects for inspection pairs that require track connectivity adjustments based on pre-press relationships.

## Inputs / Expected Context
- Inspection pair (AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. For each inspection pair (AB, CD, BE):
   [reuse skill: button-press-track-edit | when: inspection pair | provides: track edit based on pre-press relationship]
2. Apply the returned track edit to the current map state.
3. Verify the updated map reflects the desired connectivity pattern.

## Verification
Confirm the track map state matches expected connectivity after applying the button press's track edit based on the pre-press relationship.

## Constraints / Guardrails
- Only applies edits to the inspection pair's directly related tracks.
- Uses the standardized button-press-track-edit skill for all inspection pairs.
- Preserves the core rule-based adjustment mechanism from the original skill.

## Output
Modified track map state with edits applied based on the pre-press relationship of the inspection pair.
