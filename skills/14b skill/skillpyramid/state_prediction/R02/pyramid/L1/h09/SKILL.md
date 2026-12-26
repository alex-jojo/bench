---
name: state-prediction-r02-h09
description: |
  Provisional Skill for Button Actions with Shared Track Edit Logic
---

# Provisional Skill for Button Actions

## Purpose
Execute button-specific track modifications by delegating relationship evaluation and edit application to a shared lower-level skill.

## When to Use
When processing button presses (K1, K2, or K3) that require track modifications based on the inspection pair's pre-press relationship state.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)
- Button-specific rules defining edit operations (add/remove) for each relationship state

## Workflow
1. Identify the button pressed and its assigned inspection pair (AB, CD, or BE).
2. [reuse skill: track-edit-based-on-relationship | when: button press | provides: relationship-based track edit]
3. Verify the resulting track map reflects the expected modification for the button's rules.

## Verification
- Confirm the inspection pair's pre-press relationship was correctly evaluated.
- Validate the track edit matches the button-specific rule (e.g., K1 adds AB when indirect).
- Ensure the modified track map aligns with the observed behavior in trajectory H09.

## Constraints / Guardrails
- Button-specific rules (e.g., K3 adds BE when disconnected) are defined in higher-level skills.
- Unresolved edge cases (e.g., K3 adding DE when indirectly connected) require further testing.
- Does not handle conflicting edits or ambiguous relationship states.

## Output
A modified track map with the button-specific edit applied based on the inspection pair's pre-press relationship.
