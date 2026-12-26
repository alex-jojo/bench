---
name: state-prediction-q07-h13
description: |
  **Skill for Instance Q07** with color-positional-rearrangement reuse
---

# State Prediction for Q07 Instance

## Purpose
Execute key presses for Instance Q07 by applying color-positional-rearrangement logic to achieve target states.

## When to Use
When executing key presses for Instance Q07, specifically for K3 (G) and K2 (R) based on observed behaviors.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B, R, or G) assigned to the chosen key
- Knowledge of the color's card positions (1–6)
- Observed behavior patterns from H13 (e.g., K3 rotation on BOTH_RIGHT)

## Workflow
1. [reuse skill: color-positional-rearrangement | when: color inspection and case detection | provides: case-specific rearrangement]
2. For K3 (G): If both G cards are in positions 4–6 (BOTH_RIGHT), apply rotation rule observed in H13 Steps 1–2.
3. For K2 (R): If R cards are split (SPLIT), apply partial shift rule observed in H13 Steps 3–4 (exact mechanics unresolved).
4. For unresolved cases (e.g., K3 with split G cards), proceed with caution and verify outcomes.

## Verification
- Confirm K3 rotation behavior matches H13 observations for G cards in BOTH_RIGHT.
- Validate K2 partial shifts for R cards in SPLIT (if applicable).
- Track unresolved cases for further analysis.

## Constraints / Guardrails
- Only applies to Instance Q07 with specific observed behaviors.
- Does not handle unresolved cases (e.g., K3 with split G cards, K2 with BOTH_LEFT/R).
- Relies on H13 observations for K3 and partial K2 behavior.

## Output
Queue state modified according to observed rules for K3 (G) and partial rules for K2 (R), with unresolved cases noted.
