---
name: key-color-branch-rearrangement-rules
description: |
  High-level schema for conditional queue permutations based on key-pressed color and branch state (BOTH_LEFT, SPLIT, BOTH_RIGHT)
---

# Key-Color Branch-Specific Rearrangement Rules

## Purpose
Define a reusable framework for conditional queue permutations triggered by key presses (K1, K2, K3), where the rearrangement depends on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color's card positions. This schema unifies all instance-specific rules observed in Q06 trajectories.

## When to Use
When executing key presses in instance Q06, after determining the branch of the inspected color's cards (based on their positions in the queue). This skill serves as a meta-pattern for all lower-level state-prediction-q06-hXX skills.

## Inputs / Expected Context
- Inspection color mapping: {"K1": "G", "K2": "B", "K3": "R"}
- Current queue state with six distinct cards
- Determined branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the inspected color

## Workflow
1. Identify the key pressed (K1, K2, K3) and its associated inspected color (G, B, R).
2. Determine the branch of the inspected color's cards (BOTH_LEFT, SPLIT, BOTH_RIGHT) by checking their positions in the queue.
3. Apply the branch-specific permutation rule for the key-color combination, as derived from Q06 trajectories (e.g., K1-G-BOTH_LEFT, K2-B-SPLIT, etc.).

## Verification
- Confirm the branch classification of the inspected color's cards before each key press.
- Validate that the applied permutation matches the observed rules for the key-branch pair (e.g., K1-G-SPLIT → swap positions 4 and 6 as in H06).

## Constraints / Guardrails
- Rules are key-branch specific and may vary between keys.
- Unobserved branches (e.g., K1/BOTH_LEFT) should not be assumed without evidence.
- Permutations are derived from instance-specific trajectories and may not generalize beyond Q06.

## Output
A queue state transformed according to the key-branch-specific permutation rule, advancing toward the target state.
