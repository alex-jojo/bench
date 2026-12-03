---
name: state-prediction-q08-h06
description: |
  Applies key-color rearrangement rules using position-case detection from a shared skill.
---

# Skill: Observed Key Press Effects for Color Rearrangement with Position Case Detection

## Purpose
Applies specific key-color rearrangement rules using position-case detection to modify card positions in the queue.

## When to Use
- When executing key presses (K1, K2, K3) for specific colors (G, R, B) based on observed patterns.

## Inputs / Expected Context
- A queue of six distinct cards (IDs and colors).
- A target color (G, R, or B) associated with a key (K1, K2, or K3).

## Workflow
1. **Detect Position Case**: Use [reuse skill: detect-position-case-and-move | when: color detection | provides: position-case analysis] to determine if the target color is in BOTH_LEFT, BOTH_RIGHT, or SPLIT positions.
2. **Apply Key-Specific Rules**:
   - **K3 (B) on SPLIT B Cards**: Cycle positions by moving the rightmost card leftward (e.g., (1,4) → (2,5), (2,5) → (3,6), (3,6) → (1,4)).
   - **K2 (R) on BOTH_LEFT R Cards**: Shift the rightmost card to the right half (positions 4–6).

## Verification
- Confirm the movement aligns with the detected position case and key-specific rules.
- Ensure the queue state reflects the applied rearrangement.

## Constraints / Guardrails
- Assumes exactly two cards of the target color exist in the queue.
- Movement rules are task-specific and must be customized for each color/key pair.

## Output
- Updated queue state after applying the position-case-specific movement.
