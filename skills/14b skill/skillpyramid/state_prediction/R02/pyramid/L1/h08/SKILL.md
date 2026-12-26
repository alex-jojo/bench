---
name: state-prediction-r02-h08
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationship (Revised)
---

# Button Press Effects Based on Inspection Pair Relationship

## Purpose
Delegate track modification logic to a shared skill that evaluates inspection pair relationships and applies button-specific edits.

## When to Use
When a button press (K1, K2, or K3) requires modifying tracks based on the connectivity state of its assigned inspection pair (AB, CD, or BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. [reuse skill: track-edit-based-on-relationship | when: button press | provides: track modification based on inspection pair relationship]
2. Verify the relationship evaluation and track edit match the button-specific rules (e.g., K2 removes CD when direct, adds CD when disconnected/indirect).

## Verification
- Confirm the relationship was evaluated correctly using the shared skill.
- Verify the track edit matches the rule for the button and relationship.
- Ensure the edit was applied to the correct track (e.g., K1's AB, K2's CD, K3's BE).

## Constraints / Guardrails
- Edge case: Step 1 (K1, AB disconnected) showed unexpected behavior (CE removed instead of AB added). This discrepancy requires further investigation but is not addressed by the shared skill.
- Relationship evaluation must be done before the button press.
- Does not handle edge cases where multiple valid edits exist for a relationship.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules.
