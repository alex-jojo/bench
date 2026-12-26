---
name: state-prediction-q08-h07
description: |
  Skill: Color-Specific Rearrangement for Split Cases using Position Detection
---

## Purpose
Apply color-specific rearrangement rules for split cases using position-case detection.

## When to Use
- When initiating a key press for a color (G, R, B) to rearrange cards based on their positions.

## Inputs / Expected Context
- A queue of six distinct cards (IDs and colors).
- A target color (G, R, or B) associated with a key (K1, K2, or K3).

## Workflow
1. **Detect Position Case**: [reuse skill: detect-position-case-and-move | when: determining position case | provides: position-case detection and movement]
2. **Apply Color-Specific Rules**:
   - If **SPLIT**:
     - **K1 (G)**: Move both G cards to the left half.
     - **K2 (R)** or **K3 (B)**: Move both R/B cards to the right half.
   - If **BOTH_LEFT** or **BOTH_RIGHT**: Behavior is untested and may vary.

## Verification
- Confirm the movement aligns with the detected position case and color-specific rules.
- Ensure the queue state reflects the applied rearrangement.

## Constraints / Guardrails
- Assumes exactly two cards of the target color exist in the queue.
- Movement rules are task-specific and must be customized for each color/key pair.

## Output
- Updated queue state after applying the position-case-specific movement.
