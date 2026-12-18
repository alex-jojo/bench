---
name: state-prediction-p01-h16
description: |
  Board Transition Rules for Glyphs g1, g2, g3 with Reused Toggle Operation
---

# Board Transition Rules for Glyphs g1, g2, g3

## Purpose
Defines transition rules for glyphs g1, g2, and g3 based on cell values and neighbor interactions, reusing a shared toggle operation for base cell flipping.

## When to Use
- When applying transition rules to a 3x3 board with glyphs g1, g2, or g3
- After initializing the board state and identifying the clicked cell

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1, g2, or g3)
- The original board state before any clicks

## Workflow
1. **Identify the clicked cell's glyph and value** from the original board state
2. **Apply base toggle operation** using [reuse skill: toggle-clicked-cell | when: cell clicked | provides: 0↔1 flip]
3. **Handle glyph-specific rules**:
   - **For g1/g3**: No additional neighbor changes (already handled by shared skill)
   - **For g2**:
     - If original value was `1`: Toggle cell to the right (if exists)
     - If original value was `0`: Toggle cell to the left (if exists)
4. **Apply all changes simultaneously** using the original board state
5. **Clip at boundaries** and preserve other cells unchanged

## Verification
- Confirm the clicked cell's value was flipped (0↔1)
- Validate neighbor toggles for g2 based on original value
- Ensure no unintended changes to other cells

## Constraints / Guardrails
- **Boundary handling**: Cells at edges cannot toggle non-existent neighbors
- **Order dependency**: Base toggle must occur before glyph-specific neighbor rules
- **Glyph specificity**: g3's neighbor rules are handled in separate skills

## Output
- Updated board state with:
  - Clicked cell value flipped (0↔1)
  - Optional neighbor toggles for g2 based on original value
