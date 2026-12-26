---
name: detect-position-case-and-move
description: |
  Determines the position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) for a given color and applies the corresponding card movement.
---

## Purpose
Detects whether two cards of a specified color are in BOTH_LEFT, BOTH_RIGHT, or SPLIT positions and applies the associated movement rule.

## When to Use
- When initiating a key press for a color (G, R, B) to rearrange cards based on their positions.

## Inputs / Expected Context
- A queue of six distinct cards (IDs and colors).
- A target color (G, R, or B) associated with a key (K1, K2, or K3).

## Workflow
1. **Identify Cards**: Locate the two cards of the target color in the queue.
2. **Determine Position Case**:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
   - **SPLIT**: One card in 1–3, one in 4–6.
3. **Apply Movement Rule**:
   - **BOTH_LEFT**: Move the rightmost card to the right half (positions 4–6).
   - **BOTH_RIGHT**: Move the leftmost card to the left half (positions 1–3).
   - **SPLIT**: Move the rightmost card to the left half (positions 1–3).

## Verification
- Confirm the movement aligns with the detected position case.
- Ensure the queue state reflects the applied rearrangement.

## Constraints / Guardrails
- Assumes exactly two cards of the target color exist in the queue.
- Movement rules are task-specific and must be customized for each color/key pair.

## Output
- Updated queue state after applying the position-case-specific movement.

[reuse skill: detect-position-case-and-move | when: position case detection | provides: position case analysis]
