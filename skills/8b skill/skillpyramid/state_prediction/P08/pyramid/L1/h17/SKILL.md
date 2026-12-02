---
name: state-prediction-p08-h17
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with base toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules based on the fundamental cell toggle operation.

## When to Use
- When handling transition rules for glyphs g1, g2, and g3
- As a specialized layer over the base cell toggle operation

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, or g3)

## Workflow
1. [reuse skill: toggle-cell-value | when: clicking any cell | provides: base toggle operation]
2. **For glyph g1**:
   - Toggle the cell directly below the clicked cell (if within bounds)
3. **For glyph g2**:
   - No additional operations required
4. **For glyph g3**:
   - No additional operations required

## Verification
- Confirm the clicked cell's value has flipped
- Verify additional toggles for g1 cells (if applicable)
- Ensure no other cells were modified

## Constraints / Guardrails
- Maintains the original boundary clipping behavior
- Does not trigger chained clicks
- Preserves glyph-specific behavior beyond base toggle

## Output
The clicked cell's value is inverted (0 ↔ 1) with glyph-specific modifications for g1
