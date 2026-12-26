---
name: state-prediction-q07-h02
description: |
  Provisional Skill for Instance Q07 with delegated color-position analysis
---

# Provisional Skill for Instance Q07

## Purpose
Execute specific key press actions for red and green cards in SPLIT cases, leveraging a reusable color-position analysis component.

## When to Use
Before pressing K2 or K3 when the inspected color's cards are in a SPLIT configuration (one in positions 1–3, one in 4–6).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (R for K2, G for K3)
- Knowledge of the color's card positions (1–6)

## Workflow
1. [reuse skill: color-positional-rearrangement | when: detecting SPLIT case for inspected color | provides: case identification and conditional execution]
2. If the detected case is SPLIT:
   - For **K2 (R)**: Swap **positions 1 and 5**.
   - For **K3 (G)**: Swap **positions 3 and 6**.

## Verification
- Confirm the SPLIT case was detected via the reused color-position analysis.
- Validate that the specific swap (1–5 for K2, 3–6 for K3) was applied.

## Constraints / Guardrails
- Only applicable when the inspected color's cards are in a SPLIT configuration.
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing).
- K1 behavior remains unresolved and should not be assumed.

## Output
A queue state modified by swapping positions 1–5 (for K2) or 3–6 (for K3) when the inspected color is in a SPLIT case.
