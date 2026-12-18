---
name: state-prediction-p08-h05
description: |
  Skill: Button Transition Rules for Glyphs g1, g2, g3 with base toggle reuse
---

# Skill: Button Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific neighbor toggles after using a reusable base toggle operation for the clicked cell.

## When to Use
- When handling transitions for glyphs g1, g2, or g3
- After performing the base cell toggle operation

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click

## Workflow
1. [reuse skill: toggle-cell-value | when: clicked cell is toggled | provides: toggled cell value]
2. For g1: Toggle the cell to its right.
3. For g2: Toggle the cell directly below it.
4. For g3: Toggle the cell to its left (if within bounds).

## Verification
- Confirm the clicked cell's value has changed via base toggle
- Ensure neighboring cells are toggled as per glyph-specific rules
- Verify no unintended side effects from reused base operation

## Constraints / Guardrails
- Only affects the clicked cell and its specified neighbors
- Respects board boundaries for neighbor operations
- Depends on the toggle-cell-value skill for base toggle logic

## Output
- The updated board state with cell and neighbor toggles applied
