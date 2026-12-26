---
name: color-branch-rearrangement-strategy
description: |
  Abstract framework for queue rearrangement via key presses based on color distribution.
---

# Color-Branch Rearrangement Strategy

## Purpose
Provide a high-level pattern for solving queue rearrangement tasks by applying key-specific permutations contingent on the spatial distribution (BOTH_LEFT/SPLIT/BOTH_RIGHT) of the inspected color's cards.

## When to Use
When executing key presses (K1/K2/K3) to rearrange a queue of six cards, where each color (B, G, R) occurs twice and the goal is to advance toward a target state through deterministic permutations.

## Inputs / Expected Context
- A queue of six distinct cards with colors B, G, R (each appearing twice)
- Inspection color mappings (e.g., K1 inspects B, K2 inspects G, K3 inspects R)
- A defined set of lower-level skills specifying exact permutation rules for each key-color-branch triplet

## Workflow
1. **Identify Branch**: Determine the spatial distribution of the two cards of the inspected color (BOTH_LEFT, SPLIT, or BOTH_RIGHT).
2. **Apply Key-Specific Transformation**: Execute the permutation rule defined for the selected key and identified branch (e.g., K1-BOTH_LEFT swaps positions 2 and 5).
3. **Advance State**: Use the rearranged queue to progress toward the goal state, repeating the process as needed.

## Verification
- Confirm the branch was correctly identified based on the positions of the inspected color's cards.
- Validate that the key-specific permutation rule from the relevant lower-level skill was applied accurately.

## Constraints / Guardrails
- The exact permutation rules are determined by lower-level skills and must be referenced explicitly for each key-color-branch combination.
- Branch identification must precede any transformation to ensure correct application of rules.
- Unobserved key-color-branch combinations should be treated as unknown until validated through testing.

## Output
A rearranged queue state that progresses toward the goal, following the deterministic permutation rules defined for the selected key and branch.
