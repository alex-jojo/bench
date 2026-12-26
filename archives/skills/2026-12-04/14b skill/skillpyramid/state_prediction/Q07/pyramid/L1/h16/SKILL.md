---
name: state-prediction-q07-h16
description: |
  Provisional Skill for Instance Q07 with color-positional-rearrangement reuse
---

# Provisional Skill for Instance Q07

## Purpose
Delegate color-based positional rearrangement tasks to the shared `color-positional-rearrangement` skill for supported key-color cases.

## When to Use
Before pressing K1 (B) or K2 (R) when the inspected color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B, R, or G) assigned to the chosen key
- Knowledge of the color's card positions (1–6)
- Reuse reference to `color-positional-rearrangement` skill

## Workflow
1. [reuse skill: color-positional-rearrangement | when: key press (K1/K2) and color case (BOTH_LEFT/SPLIT) | provides: case-specific card rearrangement]
2. Confirm the spatial distribution was correctly identified by the shared skill.
3. Validate that the rearrangement rule for the detected case was applied by the shared skill.

## Verification
- Confirm the spatial distribution was correctly identified by the shared skill.
- Validate that the rearrangement rule for the detected case was applied by the shared skill.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue (as enforced by the shared skill).
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing) or untested scenarios (K1 with BOTH_LEFT/BOTH_RIGHT, K3).

## Output
A queue state modified according to the case-specific rearrangement rule for the inspected color, as executed by the `color-positional-rearrangement` skill.
