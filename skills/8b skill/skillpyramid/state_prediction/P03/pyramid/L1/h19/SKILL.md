---
name: state-prediction-p03-h19
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with value toggling
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific value toggling rules using a reusable cell toggle operation.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- When the task requires applying value toggling based on glyph type

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1/g2/g3)
2. **Check Value**: Note the cell's value before clicking
3. **Apply Toggle**:
   ```text
   [reuse skill: toggle-cell-value | when: cell value toggle | provides: 0 ↔ 1 flip]
   ```
4. **Boundary Handling**: Clip at board boundaries; no changes for out-of-bounds cells

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1)
- Ensure no other cells have been modified

## Constraints / Guardrails
- **No neighbor effects**: This skill only toggles the clicked cell
- **Glyph specificity**: Glyph type determines which rules apply, but neighbor interactions are handled externally
- **State preservation**: All changes are based on the board state before the click

## Output
- The clicked cell's value is flipped (0 ↔ 1)
- All other cells remain unchanged
