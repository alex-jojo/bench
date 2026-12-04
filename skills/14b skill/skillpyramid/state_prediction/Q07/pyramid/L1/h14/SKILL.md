---
name: state-prediction-q07-h14
description: |
  Provisional Skill for Instance Q07 with color-positional-rearrangement reuse
---

# Provisional Skill for Instance Q07

## Purpose
Apply color-based positional rearrangement rules for tested cases while acknowledging unresolved scenarios.

## When to Use
Before pressing K1 (B), K2 (R), or K3 (G) when the inspected color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B, R, or G) assigned to the chosen key
- Knowledge of the color's card positions (1–6)

## Workflow
1. [reuse skill: color-positional-rearrangement | when: inspected color's cards are in a known spatial configuration | provides: case-specific queue rearrangement]
2. Apply the output of the reused skill to modify the queue state according to the detected case.

## Verification
- Confirm the spatial distribution was correctly identified by the reused skill.
- Validate that the queue state reflects the case-specific rearrangement rule for the inspected color.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle untested scenarios:
  - **K2 (R):** No evidence for SPLIT or BOTH_RIGHT cases.
  - **K1 (B):** No evidence for BOTH_RIGHT (both blue cards in 4–6).
  - **K3 (G):** No evidence for BOTH_LEFT (both green cards in 1–3).

## Output
A queue state modified according to the case-specific rearrangement rule for the inspected color, as determined by the reused skill.
