---
name: state-prediction-r12-h15
description: |
  Predicts track map changes based on button press and pre-press station relationships
---

# State Prediction R12 H15

## Purpose
Predicts track map modifications for button presses by leveraging relationship-driven track edits.

## When to Use
When analyzing button press effects on track connectivity based on pre-press station relationships.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Identify the inspection pair and its pre-press relationship (direct/indirect/disconnected)
2. [reuse skill: button-press-track-edit | when: inspection pair and relationship | provides: track edit action]
3. Apply the returned track edit to the current map state
4. Verify the modified map reflects desired connectivity patterns

## Verification
Check if the track map state aligns with expected connectivity outcomes after applying the button press edit.

## Constraints / Guardrails
- Edits must follow the relationship-based logic defined in the reused skill
- No manual overrides allowed for edit decisions
- Tracks must be added/removed based on strict relationship criteria

## Output
Modified track map state with applied button press edits based on pre-press relationships
