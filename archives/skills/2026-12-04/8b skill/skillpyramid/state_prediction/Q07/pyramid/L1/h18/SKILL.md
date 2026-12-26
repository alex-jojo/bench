---
name: state-prediction-q07-h18
description: |
  Skill: Key-Driven Card Rearrangement via Shared Positioning Logic
---

# Skill: Key-Driven Card Rearrangement via Shared Positioning Logic

## Purpose
Apply color-specific card positioning rules based on key presses (K1-K3) using a shared case-handling mechanism.

## When to Use
- After identifying a key press (K1, K2, or K3) requiring card rearrangement.
- When the queue state needs transformation based on color-position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Inputs / Expected Context
- Current queue state (six distinct card IDs).
- Pressed key (K1, K2, or K3) to determine target color via inspection_colors mapping.
- Inspection_colors: {"K1": "B", "K2": "R", "K3": "G"}.

## Workflow
1. **Map Key to Color**: Use inspection_colors to determine target color (B for K1, R for K2, G for K3).
2. **Invoke Shared Logic**: 
   ```text
   [reuse skill: color-position-case-handling | when: color-position case determined | provides: case-based transformation]
   ```
   - Pass current queue state and target color to determine case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
   - Apply transformation rules defined in the shared skill.
3. **Execute Transformation**: Modify queue state based on case and color-specific rules.

## Verification
- Confirm the case classification matches observed card positions.
- Validate the queue state reflects expected rearrangement (e.g., blue cards moved to right half for K1 in SPLIT case).

## Constraints / Guardrails
- Relies on the shared skill's handling of untested cases (e.g., K3 in SPLIT).
- Does not handle invalid key presses or non-color cards.

## Output
- Updated queue state after applying color-position case transformations.
