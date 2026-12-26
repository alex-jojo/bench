---
name: state-prediction-p10-h16
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3 with shared toggle operation
---

# Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply glyph-specific transition rules based on the clicked cell's value and glyph type, using a shared cell toggle operation as the foundational action.

## When to Use
- When handling state transitions for glyphs g1, g2, and g3
- As a specialized skill for board state evolution with glyph-specific rules

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the 3x3 board
- The glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. Identify the clicked cell's glyph and current value
2. [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell value]
3. If the glyph is **g3**:
   - Toggle adjacent cells (up to 8 directions, respecting boundaries)
4. If the glyph is **g1**:
   - No additional actions required (base toggle is sufficient)
5. If the glyph is **g2**:
   - No rules are established; assume no additional actions

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- For g3, verify adjacent cells are toggled as expected
- Ensure no unintended modifications to other cells

## Constraints / Guardrails
- Only affects the clicked cell and its neighbors (for g3)
- Respects board boundaries (no wrap-around)
- Must be applied simultaneously with other cell changes
- Assumes g2 rules are undefined and left unimplemented

## Output
The clicked cell's value is toggled (0 ↔ 1), with additional neighbor toggles for g3 cells, following glyph-specific rules.
