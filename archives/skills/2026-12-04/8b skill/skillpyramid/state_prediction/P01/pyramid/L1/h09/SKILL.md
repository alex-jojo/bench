---
name: state-prediction-p01-h09
description: |
  Applies cell-toggle-rule to g1 and g3 glyphs with state-specific toggling
---

# Glyph Transition Rule Application

## Purpose
Apply the `cell-toggle-rule` to toggle g1 and g3 cells while preserving neighbor independence.

## When to Use
When handling g1 or g3 glyph transitions in a 3x3 grid where cell state inversion is required without neighbor effects.

## Inputs / Expected Context
- Grid state with g1/g3 cells (0/1 values)
- Click event on a g1 or g3 cell

## Workflow
1. **Identify glyph** - Check if the clicked cell is g1 or g3
2. **Check state** - Confirm the cell's current value (0 or 1)
3. **Invoke toggle** - Use [reuse skill: cell-toggle-rule | when: g1/g3 cell is clicked | provides: state toggle without neighbor effects]
4. **Apply changes** - Execute the toggle using the original board state
5. **Verify outcome** - Confirm the clicked cell's value flipped while neighbors remain unchanged

## Verification
- Clicked cell shows 0 ↔ 1 inversion
- Adjacent cells retain their original values
- No unintended neighbor modifications observed

## Constraints / Guardrails
- **Glyph specificity**: Only applies to g1/g3 cells
- **State independence**: Works for both 0 and 1 initial values
- **No neighbor effects**: Assumes no cross-cell interactions based on provided evidence

## Output
The clicked g1/g3 cell's value is inverted (0 ↔ 1) with no changes to neighboring cells.
