---
name: state-prediction-p02-h08
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with core toggle operation
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules by delegating the core cell toggle operation to a reusable skill.

## When to Use
When handling transition rules for glyphs g1, g2, or g3 in a 3x3 grid task. This skill assumes the core toggle operation is provided by a separate skill.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)

## Workflow
1. [reuse skill: toggle-cell | when: glyph is g1, g2, or g3 | provides: cell value inversion]
2. For glyph g1 (Buttons A, F, H):
   - Clicking a g1 cell triggers the toggle operation
   - No neighbor effects observed in evidence
3. For glyph g2 (Buttons C, D, E):
   - Clicking a g2 cell triggers the toggle operation
   - No neighbor effects observed in evidence
4. For glyph g3 (Buttons B, G, I):
   - Clicking a g3 cell triggers the toggle operation
   - No neighbor effects observed in evidence

## Verification
- Confirm the clicked cell's value has changed (0↔1)
- Ensure no neighboring cells were modified
- Verify the operation matches the glyph's documented behavior

## Constraints / Guardrails
- Relies on the toggle-cell skill for core value inversion
- No boundary-specific behavior
- No neighbor interactions
- Applies simultaneously to all cells in the board state

## Output
The clicked cell's value is inverted (0↔1) with no changes to other cells, following the glyph's documented behavior
