---
name: color-specific-key-driven-card-rearrangement
description: |
  Color-Specific Key-Driven Card Rearrangement Based on Positional Cases
---

# Color-Specific Key-Driven Card Rearrangement

## Purpose
A high-level skill that abstracts the common pattern of using color-specific keys (K1: B, K2: G, K3: R) to rearrange cards based on their positions in the queue.

## When to Use
When a key press targets the two cards of a specific color (B, G, or R) and requires rearrangement based on their initial positions (both left, both right, or split).

## Inputs / Expected Context
- A queue of six distinct cards with two of each color (R, B, G).
- A key press (K1, K2, or K3) associated with a color.
- The current positions of the two cards of the target color in the queue.

## Workflow
1. **Identify Target Cards**: Locate the two cards of the color assigned to the pressed key (e.g., K1 targets blue cards).
2. **Determine Positional Case**: 
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
   - **SPLIT**: One card is in the left half (1–3), and one is in the right half (4–6).
3. **Apply Rearrangement Rule**:
   - **BOTH_LEFT/BOTH_RIGHT**: Swap the two cards within the same half (left or right).
   - **SPLIT**: Swap the cards to opposite halves (e.g., move the left card to the right half and the right card to the left half).
4. **Modify Queue**: Adjust the queue according to the rule, ensuring the two cards of the target color are rearranged as specified.

## Verification
- Confirm that the two cards of the target color are correctly identified and rearranged based on their initial positions.
- Check that the queue reflects the expected changes after the key press.

## Constraints / Guardrails
- The queue must contain exactly six distinct cards with two of each color.
- The same key and positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT) must use the same rearrangement rule across all steps.
- Pressing a key that leaves the queue unchanged still costs an action.

## Output
A modified queue where the two cards of the target color are rearranged based on their initial positions, following the rules for BOTH_LEFT, BOTH_RIGHT, or SPLIT.
