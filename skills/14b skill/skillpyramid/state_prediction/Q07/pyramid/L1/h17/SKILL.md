---
name: state-prediction-q07-h17
description: |
  Skill: Key Press Rearrangement Rules for Q07 (Delegated to Color-Positional Rearrangement)
---

# Key Press Rearrangement Rules for Q07

## Purpose
Execute key-specific card rearrangements by delegating to the color-positional-rearrangement skill, which handles case detection, rule application, and queue modification.

## When to Use
Before pressing K1, K2, or K3 when the inspected color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B, R, or G) assigned to the chosen key
- Knowledge of the color's card positions (1–6)

## Workflow
1. [reuse skill: color-positional-rearrangement | when: inspection color and queue state | provides: modified queue state]

## Verification
- Confirm that the color-positional-rearrangement skill was correctly applied to modify the queue state.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing).
- Unresolved cases (e.g., K2 with both reds on the right) remain untested and should be avoided.

## Output
A queue state modified according to the case-specific rearrangement rule for the inspected color, as determined by the delegated skill.
