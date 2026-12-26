---
name: state-prediction-q07-h19
description: |
  Provisional Skill for Instance Q07 with color-position analysis delegation
---

# Provisional Skill for Instance Q07

## Purpose
Execute key-specific transformations for observed cases in trajectory H19, leveraging a shared color-position analysis mechanism.

## When to Use
Before pressing K2, K3, or K1 when the inspected color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT) as observed in trajectory H19.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B, R, or G) assigned to the chosen key
- Knowledge of the color's card positions (1–6)
- [reuse skill: color-positional-rearrangement | when: color cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT configuration | provides: case detection and base rearrangement]

## Workflow
1. Use [reuse skill: color-positional-rearrangement] to determine the spatial distribution of the inspected color's cards (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
2. Execute key-specific transformations based on the detected case:
   - **For K3 (G):**
     - **BOTH_LEFT**: Swap green cards and shift adjacent red cards left.
     - **BOTH_RIGHT**: Move green cards left by one and swap rightmost blue card to end.
     - **SPLIT**: Move right green card to left half and swap blue card in position 3 to right.
   - **For K2 (R):**
     - **BOTH_RIGHT**: Move red cards left by one and swap blue cards in positions 2 and 6.
     - **BOTH_LEFT**: Swap blue card in position 5 to position 1 and retain green card in position 5.

## Verification
- Confirm the spatial distribution was correctly identified via [reuse skill: color-positional-rearrangement].
- Validate that key-specific transformations match observed effects in trajectory H19 (e.g., card positions post-action).

## Constraints / Guardrails
- Only applicable to observed cases in trajectory H19 (K2, K3 behaviors).
- Does not handle untested configurations (e.g., SPLIT for K2, K1).
- Assumes exactly two cards of the inspected color exist in the queue.

## Output
A queue state modified according to key-specific transformations derived from the detected spatial configuration.
