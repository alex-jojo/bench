---
name: state-prediction-q07-h06
description: |
  Skill for Instance Q07 with delegated color-position analysis
---

# State Prediction for Q07 (H06)

## Purpose
Execute key-specific rearrangement rules for Q07, delegating color-position analysis to a shared atomic skill.

## When to Use
When performing key presses for Q07 (H06) and the inspected color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B, R, or G) assigned to the chosen key
- Knowledge of the color's card positions (1–6)

## Workflow
1. [reuse skill: color-positional-rearrangement | when: before key press | provides: spatial distribution case (BOTH_LEFT, BOTH_RIGHT, SPLIT)]
2. For **K1 (Blue)**:
   - If case is **SPLIT**, move the second-half blue card to the first half (e.g., B57 from position 4 → position 3).
3. For **K3 (Green)**:
   - If case is **SPLIT**, swap the green cards between halves (e.g., G22 and G77 swapped between positions 3 and 6).
4. For **K2 (Red)**:
   - If case is **SPLIT**, apply observed behavior (e.g., R30 from position 5 → position 1 and R77 from position 3 → position 4).
   - Note: Inconsistent behavior when red cards are split (e.g., R77 from position 2 → position 3 without moving R30).

## Verification
- Confirm the spatial distribution case was determined via the shared skill.
- Validate that key-specific rules were applied for K1 and K3 in SPLIT cases.
- Document any discrepancies in K2 behavior when cards are split.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Avoid assuming K2 behavior when cards are in the same half (BOTH_LEFT or BOTH_RIGHT).
- Do not apply rules for K1 or K3 when cards are in the same half (unconfirmed behavior).

## Output
A queue state modified according to key-specific rules for K1 and K3 in SPLIT cases, with K2 behavior documented as inconsistent.
