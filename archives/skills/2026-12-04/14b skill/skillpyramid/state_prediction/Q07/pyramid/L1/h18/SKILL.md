---
name: state-prediction-q07-h18
description: |
  Provisional Skill for Instance Q07 with Reused Color-Positional Logic
---

# Provisional Skill for Instance Q07

## Purpose
Execute specific positional swaps for observed cases in trajectory H18, delegating the general color-position analysis to the shared `color-positional-rearrangement` skill.

## When to Use
Before pressing K1, K2, or K3 when the inspected color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT) as observed in trajectory H18.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B, R, or G) assigned to the chosen key
- Knowledge of the color's card positions (1–6)

## Workflow
1. [reuse skill: color-positional-rearrangement | when: detecting spatial distribution | provides: case identification (BOTH_LEFT, BOTH_RIGHT, SPLIT)]
2. For **K1 (B - Blue):**
   - If case is **BOTH_RIGHT**, swap the leftmost B (position 4) with the card in position 2.
3. For **K2 (R - Red):**
   - If case is **BOTH_RIGHT**, shift the left R to position 3 and the right R to position 4.
   - If case is **BOTH_LEFT**, swap the leftmost card (position 1) with the rightmost card (position 6).
4. For **K3 (G - Green):**
   - If case is **BOTH_LEFT**, swap the first G (position 1) with the last card (position 6).
   - If case is **SPLIT**, swap the rightmost G (position 4) with the card in position 3.

## Verification
- Confirm the spatial distribution was correctly identified via the shared skill.
- Validate that the specific swap rules for each key and case were applied as observed in trajectory H18.

## Constraints / Guardrails
- Only applicable to the specific observed cases in trajectory H18.
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing).
- Specific rules are limited to the observed configurations and may not generalize.

## Output
A queue state modified according to the case-specific rearrangement rules for the inspected color as observed in trajectory H18.
