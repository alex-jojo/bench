---
name: state-prediction-q07-h03
description: |
  Provisional Skill for Instance Q07 with color-position analysis delegation
---

# Provisional Skill for Instance Q07

## Purpose
Execute color-specific rearrangement actions for observed cases, delegating general position analysis to a shared skill.

## When to Use
Before pressing keys K1, K2, or K3 when the inspected color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B, R, or G) assigned to the chosen key
- Knowledge of the color's card positions (1–6)

## Workflow
1. [reuse skill: color-positional-rearrangement | when: detecting spatial distribution of inspected color | provides: case classification (BOTH_LEFT, BOTH_RIGHT, SPLIT)]
2. Apply rule-specific transformations based on the detected case:
   - For **K3 (G)**:
     - **BOTH_LEFT**: Swap the two G cards and move the second to the end (observed in step 2 of H03).
     - **BOTH_RIGHT**: Shift both G cards left by one position, moving the card originally in position 4 to the end (observed in step 4 of H03).
   - For **K2 (R)**:
     - **BOTH_LEFT**: Swap position 1 with position 5 (observed in step 3 of H03).
   - For **K1 (B)**: Apply inferred SPLIT case rule (swap B cards and alter adjacent positions).

## Verification
- Confirm the spatial distribution was correctly classified by the shared skill.
- Validate that the rule-specific transformation was applied.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing).
- Rule-specific transformations are only applied for observed cases; unresolved cases remain unverified.

## Output
A queue state modified according to the case-specific rearrangement rule for the inspected color.
