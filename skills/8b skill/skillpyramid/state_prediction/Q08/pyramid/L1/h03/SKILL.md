---
name: state-prediction-q08-h03
description: |
  Applies position-based card movement rules for K1/G, K2/R, K3/B using shared position-case detection logic
---

## Purpose
Apply position-based card movement rules for K1/G, K2/R, K3/B using shared position-case detection logic.

## When to Use
- When pressing a key (K1, K2, K3) to rearrange cards based on their positions.

## Inputs / Expected Context
- A queue of six distinct cards (IDs and colors).
- A key press (K1, K2, or K3) indicating the target color (G, R, or B).

## Workflow
1. **Identify Color**: Map the pressed key to its associated color (K1=G, K2=R, K3=B).
2. **Detect and Move**: Use [reuse skill: detect-position-case-and-move | when: color identified | provides: position-case detection and movement] to determine the position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) and apply the corresponding card movement.

## Verification
- Confirm the queue state reflects the applied movement after position-case detection.

## Constraints / Guardrails
- Assumes exactly two cards of the target color exist in the queue.
- Movement rules are governed by the shared skill's logic for consistency.

## Output
- Updated queue state after applying position-case-specific movement.
