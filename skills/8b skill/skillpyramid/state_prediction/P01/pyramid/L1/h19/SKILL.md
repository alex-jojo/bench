---
name: state-prediction-p01-h19
description: |
  Applies the base toggle operation using reusable skill for g1/g2/g3 cells, with glyph-specific neighbor rules handled separately
---

# State Prediction P01 H19

## Purpose
Applies the base toggle operation to any clicked cell (g1/g2/g3) using a reusable skill, then applies glyph-specific neighbor rules for g3 cells.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- As the foundational operation before applying glyph-specific neighbor rules for g3

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1, g2, or g3)
- The original board state for simultaneous updates

## Workflow
1. **Identify the clicked cell's value** (0 or 1) and glyph type
2. [reuse skill: toggle-clicked-cell | when: cell is clicked | provides: base toggle operation]
3. **Apply glyph-specific neighbor rules**:
   - For g3 cells, apply left neighbor toggle if original value was 1
4. **Update the board** using the original state for all changes

## Verification
- Confirm the clicked cell's value has flipped (0↔1)
- Verify g3 cells have applied left neighbor toggles when applicable
- Ensure all updates use the original board state

## Constraints / Guardrails
- **No direct neighbor effects**: Only the toggle-clicked-cell skill handles base toggles
- **Boundary handling**: Cells at edges have no additional constraints
- **Glyph specificity**: g3's neighbor rules are handled in separate skills

## Output
- The clicked cell's value is flipped (0↔1)
- g3 cells have applied left neighbor toggles if original value was 1
- All other cells remain unchanged
