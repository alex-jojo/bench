---
name: state-prediction-p10-h11
description: |
  Applies glyph-specific rules using the shared toggle-cell-value operation
---

# Skill for Glyph-Specific Transition Rules

## Purpose
Applies glyph-specific transition rules by reusing the shared toggle-cell-value operation for cell state flipping.

## When to Use
- When applying glyph-specific rules after toggling a cell's value
- For tasks requiring differential neighbor interactions based on glyph

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The cell's current value (0 or 1)
- The original board state for simultaneous updates

## Workflow
1. [reuse skill: toggle-cell-value | when: cell clicked | provides: value toggle]
2. **For glyph g1**: Apply no additional changes (base toggle only)
3. **For glyph g2**: Apply no additional changes (base toggle only)
4. **For glyph g3**: Apply no additional changes (base toggle only)
5. Maintain original neighbor interaction rules from the trajectory

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Ensure no unintended neighbor modifications
- Validate glyph-specific rules match observed behavior

## Constraints / Guardrails
- Only affects the clicked cell's value
- Preserves neighbor interaction rules from the trajectory
- Respects board boundaries
- Must be applied simultaneously with other cell changes

## Output
The clicked cell's value is flipped (0 ↔ 1) using the shared toggle operation, with glyph-specific rules applied as observed in the trajectory.
