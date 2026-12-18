---
name: state-prediction-p08-h12
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 using shared toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a shared cell toggle operation for g1, g2, and g3 glyphs.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- After identifying the clicked cell's glyph and value

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click
- [reuse skill: toggle-cell-value | when: cell toggle needed | provides: 0↔1 flip]

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3)
2. **Check Cell Value**: 
   - For **g1** and **g3**, check if the cell was 1 before the click
   - For **g2**, no value check is needed
3. **Apply Shared Toggle**:
   - [reuse skill: toggle-cell-value | when: cell toggle needed | provides: 0↔1 flip]
4. **Apply Glyph-Specific Rules**:
   - **g1**: If original value was 1, toggle down neighbor
   - **g3**: If original value was 1, toggle right neighbor
5. **Boundary Handling**: Clip at board boundaries (e.g., no right neighbor for column 3 cells)

## Verification
- Confirm the clicked cell's value has changed via shared toggle
- Ensure neighboring cells are toggled as per glyph-specific rules
- Validate boundary conditions prevent out-of-bounds modifications

## Constraints / Guardrails
- Relies on [reuse skill: toggle-cell-value] for core cell toggle
- Maintains glyph-specific neighbor interaction logic
- Applies only to g1, g2, and g3 glyphs
- Respects board boundaries for neighbor operations

## Output
- The updated board state with cell and neighbor changes as per glyph rules
