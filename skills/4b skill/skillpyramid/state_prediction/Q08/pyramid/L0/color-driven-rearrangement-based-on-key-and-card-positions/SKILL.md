---
name: color-driven-rearrangement-based-on-key-and-card-positions
description: |
  A high-level skill that orchestrates color-based card rearrangements using key presses, following position-based rules for each color.
---

# Color-Driven Rearrangement Based on Key and Card Positions

## Purpose
A high-level skill that orchestrates color-based card rearrangements using key presses, following position-based rules for each color.

## When to Use
When the task involves rearranging cards based on color and their positions relative to the queue's halves.

## Inputs / Expected Context
- Current queue state (6 distinct cards)
- Color of the key being pressed (G, R, B)
- Positions of the two cards of that color (BOTH_LEFT, BOTH_RIGHT, or SPLIT)

## Workflow
1. Identify the two cards of the key's color in the current queue.
2. Determine their positions relative to the queue's halves (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
[reuse skill: state-prediction-q08-h01 | when: key pressed and positions determined | provides: rearrangement based on color and position]
5. Repeat until the target queue state is achieved or the budget is exhausted.

## Verification
Check if the queue state matches the target after applying the rules. Confirm that each key press adheres to the color-position-based rearrangement logic.

## Constraints / Guardrails
- The same key and case (color and position) must use the same rearrangement rule.
- Each key press costs one action, even if no change occurs to the queue.
- The queue must always contain six distinct cards.

## Output
The rearranged queue state after applying the color-based rules, or a confirmation of failure if the target state is not achieved within the budget.
