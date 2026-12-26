---
name: state-prediction-q05-h13
description: |
  Provisional Skill for Instance Q05 with color-branch rearrangement delegation
---

# Provisional Skill for Instance Q05

## Purpose
Execute key-specific queue rearrangements for instance Q05 by delegating to the color-branch-rearrangement base skill with task-specific permutation rules.

## When to Use
When processing key presses (K1/K2/K3) for instance Q05 and the inspected color's cards are in a specific branch configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. Identify the key press (K1/K2/K3) and its associated inspection color
2. Determine the branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color's cards
3. [reuse skill: color-branch-rearrangement | when: key press and branch type identified | provides: queue rearranged per key-specific permutation rules]

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules defined for instance Q05, as implemented by the color-branch-rearrangement skill.

## Constraints / Guardrails
- Only applicable for instance Q05 with the specific permutation rules defined in the color-branch-rearrangement skill
- Requires the base color-branch-rearrangement skill to be available for execution
- Does not handle edge cases where the branch type cannot be determined

## Output
A rearranged queue state following the instance-specific permutation rules for Q05, executed via the color-branch-rearrangement base skill.
