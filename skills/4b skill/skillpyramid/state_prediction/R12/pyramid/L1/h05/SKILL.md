---
name: state-prediction-r12-h05
description: |
  Predicts track map changes after a button press based on pre-press relationships of inspection pairs.
---

# State Prediction - H05

## Purpose
Predicts track modifications for button presses by delegating to a reusable relationship-driven track edit mechanism.

## When to Use
When analyzing button press effects for inspection pairs (AB, CD, BE) based on pre-press connectivity states.

## Inputs / Expected Context
- Inspection pair (AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Identify the inspection pair and its pre-press relationship (direct/indirect/disconnected).
2. [reuse skill: button-press-track-edit | when: relationship-driven track edit | provides: track connectivity adjustment]
3. Apply the edit to the track map based on the pre-press relationship.
4. Verify the modified track map reflects the desired connectivity state.

## Verification
Confirm the track map state matches expected connectivity after applying the relationship-based edit.

## Constraints / Guardrails
- Edits must follow the relationship-driven logic defined in the reused skill.
- No manual overrides allowed for track modification rules.
- Only valid track connections (existing or potential) can be modified.

## Output
Predicted track map state after applying the relationship-based button press edit.
