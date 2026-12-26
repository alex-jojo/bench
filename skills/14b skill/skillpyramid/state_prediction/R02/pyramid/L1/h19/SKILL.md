---
name: state-prediction-r02-h19
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationships (Revised)
---

# Button Action Rules Based on Inspection Pair Relationships

## Purpose
Apply button-specific track edits based on the pre-press relationship (direct, indirect, disconnected) of the inspection pair using a shared relationship-evaluation mechanism.

## When to Use
When executing a button press (K1, K2, or K3) that requires modifying tracks based on the connectivity state of its assigned inspection pair (AB, CD, or BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. [reuse skill: track-edit-based-on-relationship | when: button press requires relationship-based edit | provides: relationship evaluation and track modification]
2. For unresolved cases (e.g., K1 disconnecting AB removing CE), prioritize tested actions (e.g., K2 removes CD when direct) and treat others as unconfirmed.

## Verification
- Confirm the relationship was evaluated correctly via the shared skill.
- Verify the track edit matches the rule for the button and relationship.
- Ensure the edit was applied to the correct track.
- Note unresolved cases where multiple valid edits exist.

## Constraints / Guardrails
- Edit targets depend on the button and relationship (defined in higher-level skills).
- Relationship evaluation must be done before the button press.
- Unresolved cases (e.g., K1 disconnecting AB) require fallback to tested actions.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules.
