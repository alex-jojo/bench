---
name: state-prediction-p02-h10
description: |
  Apply glyph-specific cell toggling rules using shared atomic operations
---

# Apply Glyph-Specific Cell Toggling Rules

## Purpose
Execute cell toggling based on glyph type by reusing the core toggle-cell operation for consistent state updates.

## When to Use
When resolving cell interactions in a 3x3 grid with glyph-specific toggling rules. This skill handles g1 and g2 glyphs, while g3 remains unresolved.

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Glyph type of the clicked cell (g1, g2, or g3)
- Clicked cell's position (row, column)

## Workflow
1. Identify the glyph type of the clicked cell
2. For **g1**:
   - [reuse skill: toggle-cell | when: g1 click | provides: self-toggle]
   - Flip the clicked cell's value (0→1 or 1→0)
3. For **g2**:
   - [reuse skill: toggle-cell | when: g2 click | provides: self-toggle]
   - Flip the clicked cell's value (0→1 or 1→0)
4. For **g3**:
   - No defined rule available - skip action
5. Apply all changes simultaneously using original board values

## Verification
- Confirm g1/g2 cells toggle correctly with [reuse skill: toggle-cell]
- Ensure g3 cells remain unchanged
- Validate no unintended neighbor modifications

## Constraints / Guardrails
- Only g1 and g2 glyphs have defined rules
- g3 glyphs require additional observations
- No boundary-specific behavior
- All changes apply simultaneously to the original board state

## Output
Updated board state with g1/g2 cells toggled according to their glyph rules, and g3 cells unchanged
