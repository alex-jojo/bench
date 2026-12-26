---
name: state-prediction-q12-h14
description: |
  Skill for Instance Q12 with position rearrangement delegation
---

# Instance Q12 with Delegated Rearrangement

## Purpose
Execute key-press actions for Instance Q12 by delegating card position rearrangement to a shared atomic operation.

## When to Use
When processing key presses (K1, K2, K3) in Instance Q12, specifically for observed branch types (BOTH_LEFT, BOTH_RIGHT, SPLIT) involving inspected colors (B, G, R).

## Inputs / Expected Context
- Current queue of six distinct cards
- Pressed key (K1, K2, K3) with its assigned inspection color (B, G, R)
- Positions of the two cards matching the inspection color

## Workflow
1. Identify the two cards of the inspection color for the pressed key.
2. Determine the branch type (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on their positions.
3. [reuse skill: card-position-rearrangement | when: key press + branch type | provides: card position rearrangement]
4. Verify the new queue state matches the expected rearrangement pattern from historical observations for this instance.

## Verification
- Confirm branch type determination matches historical patterns (e.g., K2-G BOTH_LEFT triggers specific swaps).
- Validate the rearranged queue aligns with previously observed outcomes for this instance.

## Constraints / Guardrails
- Only applicable for the specific key-color pairs defined in Instance Q12 (K1-B, K2-G, K3-R).
- Position-specific edge cases (e.g., K1-B SPLIT with varying positions) require explicit historical validation.

## Output
A queue state transformed according to the key's rule for the determined branch type, as historically observed in Instance Q12.
