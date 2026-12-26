---
name: state-prediction-q08-h15
description: |
  Skill that applies position-case-based card movement for K1 (G) and K2 (R) using shared detection logic.
---

## Purpose
Applies position-case-based card movement for K1 (G) and K2 (R) using shared detection logic.

## When to Use
- When initiating a key press for K1 (G) or K2 (R) to rearrange cards based on their positions.

## Inputs / Expected Context
- A queue of six distinct cards (IDs and colors).
- A target color (G for K1, R for K2) associated with the key.

## Workflow
1. **Identify Key and Color**: Determine the color (G for K1, R for K2) based on the pressed key.
2. **Detect Position Case and Apply Movement**: [reuse skill: detect-position-case-and-move | when: color is identified | provides: position-case detection and movement]

## Verification
- Confirm the movement aligns with the detected position case.
- Ensure the queue state reflects the applied rearrangement.

## Constraints / Guardrails
- Assumes exactly two cards of the target color exist in the queue.
- Movement rules are task-specific and must be customized for each color/key pair.

## Output
- Updated queue state after applying the position-case-specific movement.
