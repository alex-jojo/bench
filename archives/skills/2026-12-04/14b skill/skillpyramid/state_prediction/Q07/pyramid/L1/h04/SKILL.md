---
name: state-prediction-q07-h04
description: |
  Provisional Skill for Instance Q07 with color-position analysis delegation
---

# Provisional Skill for Instance Q07

## Purpose
Apply key-specific transformations based on the spatial distribution of the inspected color's cards, delegating case detection and base rearrangement to a shared atomic skill.

## When to Use
Before pressing K1, K2, or K3 when the inspected color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT) and the key-specific transformation rules apply.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned inspection color (B, R, or G)
- Knowledge of the color's card positions (1–6)

## Workflow
1. [reuse skill: color-positional-rearrangement | when: detecting card positions | provides: case determination and base rearrangement]
2. For K1 (B - Blue): 
   - Apply the transformation only when the case is SPLIT (one B card in left half, one in right half).
3. For K2 (R - Red): 
   - Apply the transformation when the case is BOTH_RIGHT (both R cards in right half) and they are non-adjacent, or when adjacent.
4. For K3 (G - Green): 
   - Apply the transformation only when the case is SPLIT (one G card in left half, one in right half).

## Verification
- Confirm the spatial distribution was correctly identified by the shared skill.
- Validate that the key-specific transformation rule was applied (e.g., K1 moves right B card left, K2 swaps adjacent R cards).

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing).
- Key-specific rules must be explicitly applied after the shared skill's base rearrangement.

## Output
A queue state modified according to the key-specific transformation rule for the inspected color, as determined by the shared skill's case analysis.
