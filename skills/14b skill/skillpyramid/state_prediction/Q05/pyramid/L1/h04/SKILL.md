---
name: state-prediction-q05-h04
description: |
  Skill for Instance Q05
---

# State Prediction for Q05 Instance

## Purpose
Predict queue transformations for specific key presses based on color-branch-specific rearrangement rules.

## When to Use
When executing key presses (K1/K2/K3) in Q05 instance scenarios where color-specific branch configurations (BOTH_LEFT, BOTH_RIGHT, SPLIT) are present.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. Identify the positions of both cards for the inspected color in the current queue
2. Determine the branch type (BOTH_LEFT if both cards in positions 1-3, BOTH_RIGHT if both in 4-6, SPLIT if one in each half)
3. [reuse skill: color-branch-rearrangement | when: key press and branch type identified | provides: queue rearrangement based on key and branch]

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, without modifying any other cards.

## Constraints / Guardrails
- Requires exact branch type identification before execution
- Only applicable when exactly two cards of the inspected color exist in the queue
- Unresolved cases (e.g., K3's rotational pattern beyond initial steps) may require additional validation

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type
