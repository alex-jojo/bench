---
name: key-color-position-based-rearrangement
description: |
  Rearranges two cards of a specific color based on their positions in the queue when a key is pressed.
---

# Key-Color Position-Based Rearrangement

## Purpose
Rearranges two cards of the inspected color (B, G, or R) based on their positions in the queue when a key (K1, K2, or K3) is pressed.

## When to Use
When a key press (K1/B, K2/G, K3/R) is performed, and the two cards of the inspected color are in positions that determine the rearrangement (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- A key press (K1, K2, or K3) with an associated color (B, G, or R).
- The current state of the queue, containing six distinct cards with two of each color.

## Workflow
1. Identify the color of the pressed key (B, G, or R).
2. Locate the two cards of the inspected color in the queue.
3. Determine their positions:
   - BOTH_LEFT: Both cards are in positions 1–3.
   - BOTH_RIGHT: Both cards are in positions 4–6.
   - SPLIT: One card is in positions 1–3, and the other is in 4–6.
4. Apply the rearrangement rule based on the positions:
   - BOTH_LEFT: Move the two cards to the left half (positions 1–3).
   - BOTH_RIGHT: Move the two cards to the right half (positions 4–6).
   - SPLIT: Swap the two cards to balance their positions across the halves.
5. Execute the rearrangement, ensuring the same key and case (e.g., K1 with B cards) always use the same rule.

## Verification
- Confirm that the two cards of the inspected color are correctly rearranged based on their initial positions.
- Check that the key press action costs one action even if the queue remains unchanged.
- Validate that the final queue matches the goal state if the target is reached.

## Constraints / Guardrails
- The same key and case (e.g., K1 with B cards) always use the same rearrangement rule.
- The action must be performed within the budget, even if the queue does not change.
- The rearrangement rules must align with the observed patterns across all lower-level skills.

## Output
A queue where the two cards of the inspected color are rearranged based on their initial positions, following the key press rules.
