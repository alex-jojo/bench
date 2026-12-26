---
name: state-prediction-q12-h13
description: |
  Skill for Instance Q12 with position-rearrangement reuse
---

# State Prediction for Instance Q12

## Purpose
Execute card position rearrangements for key presses (K1, K2, K3) by delegating to the shared card-position-rearrangement skill.

## When to Use
When processing key presses (K1, K2, K3) in instance Q12, specifically when the inspected color's cards are in positions requiring rearrangement.

## Inputs / Expected Context
- Current queue of six distinct cards
- Key press (K1, K2, K3) and its associated inspection color (B, G, R)
- Positions of the two cards of the inspected color

## Workflow
1. Identify the two cards of the inspected color in the queue.
2. Determine the branch type (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on their positions.
3. [reuse skill: card-position-rearrangement | when: key press with valid branch | provides: position-specific card swaps]
4. Apply the rearrangement rule defined for the specific key and branch type.

## Verification
- Confirm the branch type matches the positions of the inspected color cards.
- Ensure the rearrangement rule for the key and branch is correctly applied as per the source skill's defined pattern.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle cases where the inspected color has fewer or more than two cards.
- Branch type determination must be accurate to avoid incorrect rearrangement.

## Output
A new queue state with cards rearranged according to the key's rule for the determined branch type.
