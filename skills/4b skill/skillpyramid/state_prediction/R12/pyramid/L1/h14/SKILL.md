---
name: state-prediction-r12-h14
description: |
  Identifies button edits and pre-press relationships for inspection pairs using a reusable track adjustment mechanism.
---

# State Prediction - H14

## Purpose
Identifies button press edits and pre-press relationships for inspection pairs by delegating to a reusable track adjustment skill.

## When to Use
When analyzing button press effects for inspection pairs (AB, CD, BE) and determining track modifications based on pre-press connectivity states.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Current track map state
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair

## Workflow
1. Analyze the pre-press relationship (direct/indirect/disconnected) of the inspection pair.
2. [reuse skill: button-press-track-edit | when: inspection pair and pre-press relationship | provides: track adjustment based on relationship type]
3. Apply the returned track edit to the current map state.
4. Verify the modified map reflects the desired connectivity pattern.

## Verification
Confirm the track map state matches expected connectivity after applying the button press edit based on the pre-press relationship.

## Constraints / Guardrails
- Reuse reference must use exact parameters: inspection pair and pre-press relationship.
- No manual edits allowed; all adjustments must come from the reused skill.
- The reused skill's constraints must be preserved (e.g., no external factors influence edits).

## Output
Track map state modified by the button press edit, validated against the pre-press relationship of the inspection pair.
