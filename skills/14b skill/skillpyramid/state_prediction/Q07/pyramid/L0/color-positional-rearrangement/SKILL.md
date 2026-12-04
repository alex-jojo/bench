---
name: color-positional-rearrangement
description: |
  Determine the spatial distribution of the inspected color (BOTH_LEFT, BOTH_RIGHT, SPLIT) and apply a case-specific swap/transformation.
---

# Color-Based Positional Rearrangement

## Purpose
Identify the spatial distribution of the inspected color's cards and execute a predefined rearrangement rule based on the detected case (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## When to Use
Before any key press action when the inspected color's cards are in a known spatial configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B, R, or G) assigned to the chosen key
- Knowledge of the color's card positions (1–6)

## Workflow
1. Identify the two cards of the inspected color in the queue.
2. Determine their spatial distribution:
   - **BOTH_LEFT**: Both cards in positions 1–3
   - **BOTH_RIGHT**: Both cards in positions 4–6
   - **SPLIT**: One card in positions 1–3, the other in positions 4–6
3. [reuse skill: color-positional-rearrangement | when: case-specific rule applies | provides: execute predefined swap/transformation for detected case]

## Verification
- Confirm the spatial distribution was correctly identified.
- Validate that the rearrangement rule for the detected case was applied.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue.
- Does not handle edge cases where the color's cards are not in a valid case (e.g., one card missing).

## Output
A queue state modified according to the case-specific rearrangement rule for the inspected color.
