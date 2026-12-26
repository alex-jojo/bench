---
name: state-prediction-p03-h12
description: |
  Skill for Glyph Transition Rules (Instance P03) using toggle-cell-value
---

# Skill for Glyph Transition Rules (Instance P03)

## Purpose
Applies glyph-specific transition rules by delegating cell toggling to a reusable core operation.

## When to Use
- When handling 3x3 grid state transitions for instance P03
- When a cell with glyph g1, g2, or g3 is clicked

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the clicked cell** and its glyph type (g1/g2/g3)
2. [reuse skill: toggle-cell-value | when: cell is clicked | provides: value toggle]
3. **Apply changes simultaneously** using the original board state
4. **Document the glyph type** for task-specific analysis

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1)
- Ensure no other cells have been modified
- Record the glyph type for trajectory analysis

## Constraints / Guardrails
- **No neighbor effects**: This operation does not modify adjacent cells
- **Boundary handling**: Edge cells are treated as valid, but only the clicked cell is modified
- **State preservation**: All changes are applied based on the board state before the click

## Application Procedure
1. For any cell with glyph **g1**, **g2**, or **g3**, clicking it **toggles its state** (0 → 1 or 1 → 0) via the toggle-cell-value skill.  
2. **No neighboring cells are modified** based on the observed trajectory.  
3. Apply changes **simultaneously** using the original board state before the click.
