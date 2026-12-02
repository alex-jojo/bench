---
name: color-position-rearrangement
description: |
  Applies standardized rules to rearrange two cards of a color based on their positional state (BOTH_LEFT, BOTH_RIGHT, SPLIT)
---

# Color-Position-Based Rearrangement

## Purpose
Rearrange two cards of a given color based on their current positional state, following standardized rules for both halves and split configurations.

## When to Use
- When a key press is associated with a color (K1/B, K2/R, K3/G)
- When the two cards of the color are in positions 1–3 (BOTH_LEFT), 4–6 (BOTH_RIGHT), or split (one in each half)

## Inputs / Expected Context
- A queue of six distinct cards with IDs
- A key press associated with a color (K1, K2, or K3)
- The positional state of the two cards of the color (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. **Identify the color** associated with the key press (K1/B, K2/R, K3/G).
2. **Determine the positional state** of the two cards:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
   - **SPLIT**: One card is in 1–3, the other in 4–6.
3. [reuse skill: color-position-rearrangement | when: positional state is determined | provides: rearrangement rules]
4. **Apply the rearrangement rule**:
   - **BOTH_LEFT**: Move both cards to positions 4–6.
   - **BOTH_RIGHT**: Move both cards to positions 1–3.
   - **SPLIT**: Swap the positions of the two cards (left card to right half, right card to left half).
5. **Cost one action** regardless of whether the queue changes.

## Verification
- Confirm the positional state of the color cards before and after the action.
- Ensure the rearrangement follows the rule for the identified state.
- Verify the action cost is applied.

## Constraints / Guardrails
- The same key and positional state always use the same rearrangement rule.
- The action costs one action even if the queue remains unchanged.
- This skill assumes consistent behavior across all instances for the same color and positional state.

## Output
A rearranged queue with the two cards of the specified color moved according to the positional state rules.
