---
name: color-based-conditional-card-rearrangement
description: |
  Performs color-specific card rearrangements based on the spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) of inspected colors (B, R, G) using key presses (K1, K2, K3).
---

# Color-Based Conditional Card Rearrangement

## Purpose
This skill encapsulates the hierarchical pattern of rearranging cards through conditional key actions that depend on the spatial distribution of inspected colors (B, R, G) in the queue.

## When to Use
Use when solving tasks that require rearranging cards by pressing keys (K1, K2, K3) whose actions depend on whether the inspected color's two cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT positions.

## Inputs / Expected Context
- Current queue state (six distinct cards with colors B, R, G, each appearing twice)
- Inspected color (B, R, G) determined by the key pressed (K1, K2, K3)
- Distribution status (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the inspected color's cards

## Workflow
1. Identify the inspected color based on the pressed key (K1 → B, K2 → R, K3 → G).
2. Determine the spatial distribution of the two cards of the inspected color:
   - BOTH_LEFT: both cards in positions 1–3
   - BOTH_RIGHT: both cards in positions 4–6
   - SPLIT: one card in positions 1–3, one in positions 4–6
3. Execute the key press, triggering a color-specific rearrangement rule that depends on the identified distribution.

## Verification
- Confirm that the queue state changes according to the expected rearrangement for the inspected color and its distribution.
- Ensure the action aligns with the lower-level skill rules for the specific key and distribution case.

## Constraints / Guardrails
- Specific rearrangement rules for each key and distribution are defined in lower-level skills (e.g., state-prediction-q05-hXX).
- This skill does not implement concrete actions; it delegates to lower-level skills based on the inspected color and distribution.

## Output
A rearranged queue state resulting from the application of the key's rule for the inspected color's distribution.
