---
name: color-based-key-driven-card-rearrangement-merged
description: |
  A canonical skill for rearranging card queues based on color-identified keys (K1: Blue, K2: Green, K3: Red) and position-dependent rules for B, G, R colors.
---

# Color-Based Key-Driven Card Rearrangement Merged

## Purpose
This skill provides a unified framework for rearranging card queues using color-identified keys and position-dependent rules, merging the common patterns from related abstract frameworks.

## When to Use
- When a key press (K1, K2, or K3) is executed, and the color of the key determines the target color of the cards to be rearranged.
- When the positions of the two cards of the target color are in the left half (BOTH_LEFT), right half (BOTH_RIGHT), or split (SPLIT) across the queue.

## Inputs / Expected Context
- A queue of six distinct cards, with two cards of each color (B, G, R).
- The color of the key being pressed (K1: Blue, K2: Green, K3: Red).
- The positions of the two cards of the target color in the queue (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Workflow
1. **Identify the Key and Color**: Determine the color associated with the key press (K1: Blue, K2: Green, K3: Red).
2. **Determine Card Positions**: Check the positions of the two cards of the target color in the queue.
3. **Apply Position-Based Rule**:
   - **BOTH_LEFT**: Move the cards to the right half (positions 4–6) or swap them within the left half.
   - **BOTH_RIGHT**: Move the cards to the left half (positions 1–3) or swap them within the right half.
   - **SPLIT**: Swap the cards between the left and right halves or move them to specific positions based on their initial placement.
4. **Execute Rearrangement**: Apply the determined rule to rearrange the cards in the queue.
5. **Check for Goal Completion**: Verify if the rearrangement leads to the target state (e.g., specific card positions).

## Verification
- Confirm that the rearrangement follows the color-specific rules for the key press.
- Validate that the positions of the target color cards align with the expected branch (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- Ensure that the final state matches the target configuration or meets the success criteria.

## Constraints / Guardrails
- The rules are based on observed patterns from lower-level skills and may vary for untested cases (e.g., BOTH_LEFT for K2 or K3).
- The exact mechanics for SPLIT cases may differ across keys and require further validation.
- The skill assumes consistency in the same key and case, as per the lower-level skills.

## Output
A rearranged queue of six cards, reflecting the color-based key-driven transformation based on the target color and position rules. The output is a canonical capability that merges the shared functionality from the source skills.
