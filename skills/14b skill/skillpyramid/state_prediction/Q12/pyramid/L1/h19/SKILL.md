---
name: state-prediction-q12-h19
description: |
  Skill for Instance Q12 with position-rearrangement delegation
---

# State Prediction for Instance Q12

## Purpose
Execute card position rearrangement operations based on key-color inspection and branch type, delegating to the shared card-position-rearrangement skill.

## When to Use
When processing key presses (K1, K2, K3) in instance Q12, specifically for the observed cases where:
- K3 (R inspection) triggers BOTH_LEFT
- K2 (G inspection) triggers BOTH_RIGHT
- K1 (B inspection) triggers BOTH_RIGHT or SPLIT

## Inputs / Expected Context
- Current queue of six distinct cards
- Inspection color assigned to the pressed key (K1: B, K2: G, K3: R)
- Positions of the two cards of the inspected color

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with valid branch | provides: card position rearrangement]
2. Confirm branch type matches inspected color card positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT) based on the key's inspection color and card positions.
3. Ensure the specific key-branch combination is supported (K3-BOTH_LEFT, K2-BOTH_RIGHT, K1-BOTH_RIGHT/SPLIT) and avoid assumptions for unresolved cases.

## Verification
- Confirm branch type matches inspected color card positions
- Validate that the delegated rule from card-position-rearrangement was applied correctly
- Check for unresolved cases (K2-BOTH_LEFT, K1-BOTH_LEFT) and avoid assumptions

## Constraints / Guardrails
- Only applicable for observed cases (K3-BOTH_LEFT, K2-BOTH_RIGHT, K1-BOTH_RIGHT/SPLIT)
- Unresolved cases must be explicitly noted and not assumed
- Terminal reward of 0 in H19 indicates budget exhaustion despite correct step execution

## Output
A new queue state with cards rearranged according to the delegated rule for the specific key-branch combination
