---
name: state-prediction-q07-h11
description: |
  Provisional Skill for Instance Q07 with color-position analysis delegation
---

# Provisional Skill for Instance Q07

## Purpose
Execute specific key press actions for K1 and K2 by delegating color-position analysis to a shared reusable operation.

## When to Use
Use K1 when both blue cards are in the right half (positions 4–6), and K2 when red cards are split (one in left half, one in right half). Delegates to [reuse skill: color-positional-rearrangement | when: color cards match key inspection | provides: case-specific rearrangement].

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B for K1, R for K2) assigned to the chosen key
- Knowledge of the color's card positions (1–6)

## Workflow
1. [reuse skill: color-positional-rearrangement | when: color cards match key inspection | provides: case-specific rearrangement]
2. For K1 (B): If the shared skill detects BOTH_RIGHT, swap positions 2 and 4.
3. For K2 (R): If the shared skill detects SPLIT, move the right red card to position 1 and the left red card to position 2.

## Verification
- Confirm the shared skill correctly identified the color distribution case.
- Validate that the specific position swaps/moves for K1 and K2 were applied as observed in trajectory H11.

## Constraints / Guardrails
- Only applies to K1 (B) and K2 (R) behaviors observed in H11.
- Does not handle untested K2 cases (both left/right) or K3 (G) actions.
- Assumes the shared skill correctly identifies card positions and cases.

## Output
A queue state modified by either:
- K1 swapping positions 2 and 4 (when blue cards are BOTH_RIGHT)
- K2 moving split red cards to positions 1 and 2
