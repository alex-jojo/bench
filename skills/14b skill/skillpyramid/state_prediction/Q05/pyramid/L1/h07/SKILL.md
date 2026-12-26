---
name: state-prediction-q05-h07
description: |
  Skill for Instance Q05 with color-branch rearrangement delegation
---

# State Prediction for Q05 Instance

## Purpose
Predict queue state transformations for Instance Q05 by delegating to color-branch-specific rearrangement rules.

## When to Use
When executing key presses (K1/K2/K3) on Instance Q05, requiring color-branch-specific queue rearrangement.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. [reuse skill: color-branch-rearrangement | when: key press with identified branch | provides: queue rearrangement]
2. For unresolved cases:
   - If K2 (R) and branch is BOTH_LEFT/BOTH_RIGHT, test if swapping positions 2 and 5 applies
   - If K3 (G) and branch is SPLIT or BOTH_LEFT, determine behavior through experimentation

## Verification
Confirm queue state matches expected transformation from color-branch-rearrangement skill, with special attention to unresolved cases.

## Constraints / Guardrails
- Delegation to color-branch-rearrangement assumes it implements all key-branch permutations
- Unresolved cases require manual testing and validation
- Only applicable to Instance Q05 with inspection_colors {"K1": "B", "K2": "R", "K3": "G"}

## Output
Rearranged queue state following Instance Q05's specific key-branch rules, with unresolved cases marked for further testing
