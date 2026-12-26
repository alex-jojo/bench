---
name: state-prediction-r02-h05
description: |
  **Skill:**
---

- Delegates track edits to `track-edit-based-on-relationship` for K1 (AB), K2 (CD), K3 (BE) with button-specific rules for adding/removing tracks based on pre-press relationships.

# State Prediction H05 with Track Edit Reuse

## Purpose
Apply track modifications based on inspection pair relationships (direct/indirect/disconnected) for K1, K2, K3 using predefined button-specific rules via a shared relationship-evaluation skill.

## When to Use
When executing H05 steps requiring track edits conditional on the connectivity state of AB, CD, or BE.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)

## Workflow
1. [reuse skill: track-edit-based-on-relationship | when: button press | provides: relationship-based track edit]

## Verification
- Confirm the inspection pair's pre-press relationship was evaluated correctly.
- Verify the track edit matches the button-specific rule (e.g., K2 removes CD when direct, adds BC when disconnected).
- Ensure the edit was applied to the correct track as defined in the skill's workflow.

## Constraints / Guardrails
- K2's disconnected CD action may depend on other factors (e.g., existing connections to C).
- K1's target track selection when AB is disconnected requires further examples to confirm a pattern.
- Relationship evaluation must occur before the button press.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules.
