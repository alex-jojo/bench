---
name: state-prediction-r02-h14
description: |
  Provisional Skill for Instance H14 using shared track-edit logic
---

# Provisional Skill for Instance H14

## Purpose
Execute button-specific track modifications for instance H14 by delegating relationship evaluation and edit application to a shared capability.

## When to Use
When processing button presses for instance H14 (K1, K2, or K3) that require modifying tracks based on the inspection pair's pre-press relationship.

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. [reuse skill: track-edit-based-on-relationship | when: relationship evaluation needed | provides: track modification based on button/relationship rules]

## Verification
- Confirm the reuse reference correctly applies the relationship-based edit.
- Validate observed outcomes match historical patterns (e.g., K3 adds BE when disconnected).
- Ensure unresolved cases (e.g., K1's direct relationship behavior) are acknowledged.

## Constraints / Guardrails
- K1's behavior when AB is direct remains unverified and requires further observation.
- K2's rule set is partially defined and needs additional data for completeness.
- Relationship evaluation must occur before the button press.

## Output
A modified track map with edits applied according to the inspection pair's pre-press relationship and button-specific rules.
