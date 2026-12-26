---
name: state-prediction-q07-h10
description: |
  Provisional Skill for Instance Q07 with Delegated Color Rearrangement
---

# Provisional Skill for Instance Q07

## Purpose
Execute key-specific actions for instance Q07, delegating color-position analysis to the shared `color-positional-rearrangement` skill.

## When to Use
- For K1 (B): When both blue cards are in the left half (positions 1–3).
- For K2 (R): When red cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
- For K3 (G): When green cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards.
- Inspection color (B, R, or G) assigned to the chosen key.
- Knowledge of the color's card positions (1–6).

## Workflow
1. For K1 (B): 
   - Use [reuse skill: color-positional-rearrangement | when: BOTH_LEFT | provides: swap positions 1 ↔ 4].
2. For K2 (R):
   - Detect spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) via [reuse skill: color-positional-rearrangement].
   - Apply transformation based on observed behavior (split cases may be inconsistent).
3. For K3 (G):
   - Detect spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) via [reuse skill: color-positional-rearrangement].
   - Apply transformation based on observed behavior (e.g., split → swap positions 3 ↔ 6).

## Verification
- Confirm K1 triggers the predefined swap when both blue cards are in the left half.
- Validate K2/K3 behavior matches observed patterns (e.g., split cases may vary).

## Constraints / Guardrails
- K1 only applies when both blue cards are in the left half.
- K2/K3 behavior in split cases is unresolved and may depend on untested factors.
- Only applicable when exactly two cards of the inspected color exist in the queue.

## Output
- Modified queue state based on key-specific rules and detected spatial configurations.
