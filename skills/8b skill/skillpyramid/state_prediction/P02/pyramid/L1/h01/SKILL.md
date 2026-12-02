---
name: state-prediction-p02-h01
description: |
  Skill: Apply glyph-specific toggling using toggle-cell for g1, g2, g3
---

# Skill: Glyph-Specific Toggling with Toggle-Cell

## Purpose
Apply glyph-specific cell toggling rules using the toggle-cell operation for g1, g2, and g3 glyphs.

## When to Use
- When handling cell clicks with glyphs g1, g2, or g3
- When needing to apply glyph-specific toggling logic with shared toggle-cell

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. **For g1**: [reuse skill: toggle-cell | when: clicking g1 cell | provides: toggle]  
2. **For g2**: [reuse skill: toggle-cell | when: clicking g2 cell | provides: toggle]  
3. **For g3**:  
   a. [reuse skill: toggle-cell | when: clicking g3 cell | provides: toggle]  
   b. If the clicked cell was originally 1, toggle the cell to the right (if within bounds)

## Verification
- Confirm the clicked cell's value has flipped
- Ensure neighboring cells remain unchanged
- Validate that all updates occur simultaneously
- Verify right-cell toggling for g3 when original value was 1

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)
- No cascading or chained interactions
- Only the clicked cell and its right neighbor (for g3) are modified

## Output
- The clicked cell's value is inverted (0 ↔ 1)
- All other cells remain in their original state
- For g3, the cell to the right is toggled if the original value was 1
