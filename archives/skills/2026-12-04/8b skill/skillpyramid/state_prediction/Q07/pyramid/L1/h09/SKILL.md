---
name: state-prediction-q07-h09
description: |
  Apply color-specific swaps based on position cases determined by color-position-case-handling
---

### Skill: Color-Specific Rearrangement via Split/Unified Cases with Case Determination  

## Purpose
Apply color-based transformations based on card position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the color-position-case-handling skill.

## When to Use
- When executing color-specific swaps for K1 (B), K2 (R), or K3 (G) based on their inspection_colors mapping.
- After determining the card position case using color-position-case-handling.

## Inputs / Expected Context
- Current queue state (six distinct card IDs).
- Target color (B, R, or G) corresponding to the key (K1, K2, K3).
- Inspection_colors mapping: {"K1": "B", "K2": "R", "K3": "G"}.
- [reuse skill: color-position-case-handling | when: determining card position cases | provides: case classification for color-based transformations]

## Workflow
1. **Determine Case**: Use [reuse skill: color-position-case-handling | when: determining card position cases | provides: case classification for color-based transformations] to classify the target color's cards as BOTH_LEFT, BOTH_RIGHT, or SPLIT.
2. **Execute Swap**:
   - **Split Case**: Swap the left card with the right card of the same color.
   - **Unified Case**: Swap the two cards with the two cards of the same color in the opposite half.
3. **Validate**: Confirm the queue state aligns with the expected transformation rules.

## Verification
- Check that the case classification matches the observed card positions.
- Validate the swap operation aligns with the documented rules for the color and case.

## Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.
- Requires proper case classification from color-position-case-handling to avoid ambiguous states.

## Output
- Updated queue state after applying the color-specific transformation based on the determined case.
