---
name: state-prediction-p10-h05
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with cell toggling
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules by delegating cell toggling to a reusable skill, while maintaining glyph-based behavior patterns.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- As a specialized skill for boards with these glyphs

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The cell's current value (0 or 1)
- The cell's position on the board (for boundary checks)

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3)
2. **Check State**: Observe the current state (0 or 1) of the clicked cell
3. [reuse skill: toggle-cell-value | when: clicking a cell | provides: toggle value]
4. **Ignore Neighbors**: No changes are applied to neighboring cells

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Ensure neighboring cells remain unaffected
- Validate that glyph-specific behavior remains consistent

## Constraints / Guardrails
- Only affects the clicked cell
- Does not modify neighboring cells
- Respects board boundaries (no wrap-around)
- Must be applied simultaneously with other cell changes
- Glyph-specific behavior remains unchanged

## Output
The clicked cell's value is flipped (0 ↔ 1) according to its glyph's rules, with no changes to other cells.
