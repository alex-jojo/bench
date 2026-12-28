---
name: key-press-rearrangement-color-position
description: |
  Abstract skill defining rules for key presses based on color and position of cards
---

# Key Press Rearrangement Rules Based on Color and Position

## Purpose
Provides a generalized framework for determining how key presses affect the queue based on the positions of color cards.

## When to Use
When the queue contains two cards of the same color (B, R, or G), and the key press action depends on their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Key pressed (K1, K2, or K3)
- Color associated with the key (B for K1, R for K2, G for K3)

## Workflow
1. Identify the two cards of the inspected color in the current queue.
2. Determine their positions:
   - BOTH_LEFT: Both in positions 1-3
   - BOTH_RIGHT: Both in positions 4-6
   - SPLIT: One in each half
3. Apply the corresponding rule:
   - BOTH_LEFT/BOTH_RIGHT: Move the two cards to the opposite half
   - SPLIT: Swap the two cards
4. Execute the rearrangement while preserving the queue's other cards.

## Verification
Check that the resulting queue matches observed patterns in trajectories, including:
- Consistent movement between halves for BOTH_LEFT/BOTH_RIGHT
- Swapping for SPLIT cases
- Preservation of non-inspected cards

## Constraints / Guardrails
- Rules apply only to the inspected color's cards
- Movement between halves follows position-based logic
- Swapping in SPLIT cases is consistent across keys
- Unobserved edge cases (e.g., K2 in BOTH_LEFT) remain undefined

## Output
A modified queue reflecting the key press's effect based on the color's card positions.
