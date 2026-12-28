---
name: state-prediction-r12-h07
description: |
  Predicts track map changes after a button press by delegating relationship-based track edits to a specialized skill.
---

# State Prediction - H07

## Purpose
Predicts track map modifications based on pre-press station relationships for inspection pairs.

## When to Use
When analyzing button press effects on track connectivity for inspection pairs (AB, CD, BE).

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Determine the pre-press relationship of the inspection pair (direct/indirect/disconnected).
[reuse skill: button-press-track-edit | when: pre-press relationship determined | provides: track edit based on relationship]
2. Verify the track map state reflects desired connectivity after the edit.

## Verification
Confirm the track map state matches expected connectivity patterns after applying relationship-driven edits.

## Constraints / Guardrails
- Edits must follow the button-press-track-edit skill's defined rules.
- No external factors influence track modification decisions.
- Edits must directly or indirectly connect inspection pair stations as per the relationship type.

## Output
Predicted track map state after applying relationship-based track edits for the inspection pair.
