---
name: state-prediction-q05-h05
description: |
  Skill for Instance Q05 with color-branch rearrangement reuse
---

# Instance Q05 with Color-Branch Rearrangement

## Purpose
Execute key-specific queue rearrangements for Q05 instance using predefined color-branch rules

## When to Use
When processing key presses (K1/K2/K3) in Q05 instance where the inspected color's cards form a specific branch configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. For each key press, identify the positions of both cards for the inspected color
2. Determine the branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT)
3. [reuse skill: color-branch-rearrangement | when: key press with identified branch type | provides: queue permutation based on color and branch]
4. Apply the specific permutation rules for:
   - K1 (B) - SPLIT Case (B cards in positions 2 and 4)
   - K1 (B) - SPLIT Case (B cards in positions 1 and 5)
   - K2 (R) - BOTH_LEFT Case (R cards in positions 1 and 3)
   - K3 (G) - SPLIT Case (G cards in positions 3 and 6)

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, without modifying any other cards

## Constraints / Guardrails
- The [color-branch-rearrangement] skill handles standard cases but does not implement specific permutations
- Unresolved cases (e.g., K3 with G cards in positions 1 and 6) require additional testing
- Only applicable when exactly two cards of the inspected color exist in the queue

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type
