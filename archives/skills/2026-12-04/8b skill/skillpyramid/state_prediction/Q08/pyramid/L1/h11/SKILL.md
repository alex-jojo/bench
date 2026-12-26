---
name: state-prediction-q08-h11
description: |
  Skill that applies position-case-based card movement for K1 (G) using a reusable detection mechanism.
---

## Purpose
Applies position-case-specific card movement for K1 (G) using a reusable detection mechanism.

## When to Use
- When initiating a key press for K1 (G) to rearrange cards based on their positions.

## Inputs / Expected Context
- A queue of six distinct cards (IDs and colors).
- A target color (G) associated with K1.

## Workflow
1. [reuse skill: detect-position-case-and-move | when: detecting G card positions | provides: position-case detection and movement]
2. **Apply K1-specific logic:** If the position case is SPLIT, swap the rightmost card (position 4) with the leftmost card (position 1).  
3. **Verify:** Confirm the queue state reflects the applied rearrangement.

## Verification
- Confirm the movement aligns with the detected position case for G cards.
- Ensure the queue state reflects the applied rearrangement for K1's SPLIT rule.

## Constraints / Guardrails
- Assumes exactly two G cards exist in the queue.
- Movement rules are task-specific and must be customized for K1 (G).

## Output
- Updated queue state after applying the position-case-specific movement for K1 (G).
