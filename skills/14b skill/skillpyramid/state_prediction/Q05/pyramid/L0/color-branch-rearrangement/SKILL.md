---
name: color-branch-rearrangement
description: |
  Apply key-specific queue rearrangement based on inspected color and branch type
---

# Color-Branch Rearrangement Base

## Purpose
Provide a reusable framework for applying predefined permutations to a queue based on the inspected color (B/R/G) and branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## When to Use
When executing a key press (K1/K2/K3) and the inspected color's cards are in a specific branch configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping (K1: B, K2: R, K3: G)
- Identified branch type (BOTH_LEFT, BOTH_RIGHT, or SPLIT) for the inspected color

## Workflow
1. Identify the positions of both cards for the inspected color in the current queue
2. Determine the branch type (BOTH_LEFT if both cards in positions 1-3, BOTH_RIGHT if both in 4-6, SPLIT if one in each half)
3. [reuse skill: color-branch-rearrangement | when: branch type identified | provides: execute key-specific permutation rules]

## Verification
Confirm that the queue has been rearranged according to the specific permutation rules for the key and branch type, without modifying any other cards.

## Constraints / Guardrails
- This is a base component and does not implement specific permutations (those are defined in higher-level skills)
- Only applicable when exactly two cards of the inspected color exist in the queue
- Does not handle edge cases where the branch type cannot be determined

## Output
A rearranged queue state following the key-specific permutation rules for the identified branch type
