---
name: state-prediction-q05-h06
description: |
  Skill for Instance Q05 with color-branch rearrangement reuse
---

# State Prediction for Q05 Instance

## Purpose
Predict queue rearrangement outcomes for Q05 based on key presses and color-branch configurations, delegating execution to the color-branch-rearrangement base skill.

## When to Use
When executing key presses (K1/K2/K3) in Q05 instance tasks requiring color-branch-specific queue permutations.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. [reuse skill: color-branch-rearrangement | when: key press and branch type | provides: rearranged queue]

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, without modifying any other cards.

## Constraints / Guardrails
- K1 only supports SPLIT cases (unresolved for BOTH_LEFT/BOTH_RIGHT)
- K3 lacks observed SPLIT cases in training data
- Only applicable when exactly two cards of the inspected color exist in the queue

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type
