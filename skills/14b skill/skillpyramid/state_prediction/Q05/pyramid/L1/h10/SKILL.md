---
name: state-prediction-q05-h10
description: |
  Skill for Instance Q05 with color-branch rearrangement delegation
---

# State Prediction for Q05 Instance

## Purpose
Execute key-specific queue rearrangements for Instance Q05 using color-branch rules

## When to Use
When processing key presses (K1/K2/K3) for Instance Q05 and the inspected color's cards form a branch configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type for the inspected color

## Workflow
1. For the pressed key, determine its assigned inspection color (K1: B, K2: R, K3: G)
2. Identify the positions of both cards for the inspection color
3. Determine the branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT)
4. [reuse skill: color-branch-rearrangement | when: key press with identified branch | provides: queue rearrangement]
5. Apply the result of the reuse reference to update the queue state

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, without modifying any other cards

## Constraints / Guardrails
- Relies on color-branch-rearrangement for actual permutation logic
- Only applicable when exactly two cards of the inspection color exist in the queue
- Unresolved cases from original implementation remain in context (see citations)

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type
