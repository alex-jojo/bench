---
name: state-prediction-q12-h10
description: |
  Skill for Instance Q12 with card-position-rearrangement reuse
---

# State Prediction for Instance Q12

## Purpose
Execute key-press actions for instance Q12 by delegating card position rearrangement to the shared atomic operation.

## When to Use
When executing key presses (K1, K2, K3) for instance Q12, specifically for:
- K1 (B) in BOTH_LEFT/BOTH_RIGHT
- K2 (G) in SPLIT
- K3 (R) in SPLIT/BOTH_RIGHT

## Inputs / Expected Context
- Current queue of six distinct cards
- Key press (K1, K2, or K3) with associated inspection color (B, G, or R)
- Positions of the two cards matching the inspection color

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with valid branch type for Q12-h10 | provides: queue rearrangement]
2. For K1 (B):
   - BOTH_LEFT: Trigger reuse for K1-BOTH_LEFT
   - BOTH_RIGHT: Trigger reuse for K1-BOTH_RIGHT
3. For K2 (G):
   - SPLIT: Trigger reuse for K2-SPLIT
4. For K3 (R):
   - SPLIT: Trigger reuse for K3-SPLIT
   - BOTH_RIGHT: Trigger reuse for K3-BOTH_RIGHT

## Verification
- Confirm key press matches inspection color (K1-B, K2-G, K3-R)
- Validate branch type (BOTH_LEFT/BOTH_RIGHT/SPLIT) matches card positions
- Ensure reuse reference correctly maps to the card-position-rearrangement skill's rules

## Constraints / Guardrails
- Only applicable for defined key-branch combinations (no K1-SPLIT, K2-BOTH_LEFT, K3-BOTH_LEFT)
- Requires exactly two cards of the inspection color in the queue
- Does not handle invalid or unresolved cases

## Output
A new queue state with cards rearranged according to the key's rule for the determined branch type
