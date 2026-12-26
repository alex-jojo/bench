---
name: state-prediction-r02-h18
description: |
  Skill that applies track edits based on inspection pair relationships using a shared atomic capability
---

# State Prediction Rule H18

## Purpose
Execute button-press track modifications by evaluating inspection pair relationships and applying edits via a shared atomic skill

## When to Use
When processing button presses (K1, K2, K3) that require modifying tracks based on the connectivity state of their assigned inspection pairs (AB, CD, BE)

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. [reuse skill: track-edit-based-on-relationship | when: button press | provides: relationship-based track modification]
2. Apply the resulting track edit to the map state
3. Document the modification in the trajectory with specific context notes for unresolved cases

## Verification
- Confirm the relationship evaluation was correctly delegated to the shared skill
- Verify the track edit matches the expected outcome for the button/relationship combination
- Note any context-dependent exceptions in the trajectory documentation

## Constraints / Guardrails
- Unresolved cases (e.g., K1 removing CE when disconnected, K2 adding BC when disconnected) require additional context-specific handling
- The shared skill handles standard relationship-to-edit mappings but may need overrides for edge cases
- Always document deviations from standard rules in the trajectory

## Output
A modified track map with the specified track added or removed, along with documentation of any context-dependent exceptions
