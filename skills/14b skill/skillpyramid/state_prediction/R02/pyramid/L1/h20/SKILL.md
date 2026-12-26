---
name: state-prediction-r02-h20
description: |
  Toggle Inspection Pair Track or Add Alternatives Based on Relationship with Reuse
---

# Toggle Inspection Pair Track or Add Alternatives Based on Relationship

## Purpose
Toggle the inspection pair's track or add alternatives based on the pre-press relationship, delegating track modification logic to a shared skill.

## When to Use
When pressing K1, K2, or K3 to modify tracks based on the connectivity state of their assigned inspection pair (AB, CD, BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)

## Workflow
1. [reuse skill: track-edit-based-on-relationship | when: button pressed (K1, K2, K3) | provides: apply track edit based on relationship and button-specific rules]

## Verification
- Confirm the relationship evaluation was correct.
- Verify the track edit matches the button-specific rule.
- Ensure the edit was applied to the correct track.

## Constraints / Guardrails
- K1 has an exception: when AB is direct, it adds CD instead of toggling AB.
- K2 and K3 follow strict toggle rules for their assigned pairs.
- Step 2 of H20 (K2 press removing AD instead of CD) remains an unresolved edge case.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules.
