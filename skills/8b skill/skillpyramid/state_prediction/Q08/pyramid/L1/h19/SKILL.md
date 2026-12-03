---
name: state-prediction-q08-h19
description: |
  Applies color-specific movement rules based on position-case detection from the shared `detect-position-case-and-move` skill.
---

## Purpose
Applies color-specific movement rules based on position-case detection from the shared `detect-position-case-and-move` skill.

## When to Use
- When executing key presses (K1/K2/K3) for color-based card rearrangement in trajectory H19.

## Inputs / Expected Context
- A queue of six distinct cards with color IDs (G, R, B).
- A target color (G, R, or B) associated with a key (K1, K2, or K3).

## Workflow
1. **Detect Position Case**: Use `detect-position-case-and-move` to identify if the target color is in *BOTH_LEFT*, *BOTH_RIGHT*, or *SPLIT* positions.  
   - [reuse skill: detect-position-case-and-move | when: K1 pressed | provides: position-case movement for G]  
   - [reuse skill: detect-position-case-and-move | when: K2 pressed | provides: position-case movement for R]  
   - [reuse skill: detect-position-case-and-move | when: K3 pressed | provides: position-case movement for B]  

## Verification
- Confirm the movement aligns with the detected position case (e.g., *BOTH_LEFT* for K1/K2).  
- Validate queue state changes match the expected rearrangement.  

## Constraints / Guardrails
- Movement rules for K3 are **unconfirmed** and require further testing.  
- Assumes consistent behavior for the same key and case (e.g., *BOTH_LEFT* for K1).  
- Movement rules are task-specific and must be customized for each color/key pair.  

## Output
- Updated queue state after applying the position-case-specific movement for the target color.
