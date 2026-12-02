---
name: color-specific-position-based-rearrangement-framework
description: |
  A high-level framework for using key presses to rearrange color pairs in the queue based on their initial positions, applicable across all color-specific tasks.
---

# Color-Specific Position-Based Rearrangement Framework

## Purpose
This skill provides a general framework for using key presses to rearrange color pairs in the queue based on their initial positions, applicable across all color-specific tasks.

## When to Use
When a key (K1, K2, or K3) is pressed, and the two cards of the assigned color are in a specific positional relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT), the skill guides the rearrangement of those cards.

## Inputs / Expected Context
- A key press (K1, K2, or K3) for a color (R, B, G).
- The current state of the queue, including the positions of the two cards of the assigned color.

## Workflow
1. Identify the two cards of the color assigned to the pressed key.
2. Determine their positional relationship: BOTH_LEFT (both in positions 1–3), BOTH_RIGHT (both in positions 4–6), or SPLIT (one in each half).
3. Apply the appropriate rearrangement rule based on the positional case and the key pressed:
   - **BOTH_LEFT**: Swap the two cards.
   - **BOTH_RIGHT**: Swap the two cards.
   - **SPLIT**: Swap the two cards between the halves.
4. Execute the rearrangement, ensuring the same rule applies consistently for the same key and case.

## Verification
Confirm that the queue state reflects the expected rearrangement of the color-specific cards based on their initial positions and the key press.

## Constraints / Guardrails
- The same key and case (BOTH_LEFT, BOTH_RIGHT, SPLIT) must use the same rearrangement rule.
- The exact mechanism for rearrangement (e.g., swapping, moving to ends) may vary between specific skills but must align with the color and position-based logic.
- The skill does not specify detailed rules for edge cases, relying on lower-level skills to handle specific implementations.

## Output
A rearranged queue where the two cards of the pressed color are positioned according to the rules defined by their initial positions and the key press.
