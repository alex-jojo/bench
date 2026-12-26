---
name: state-prediction-p02-h18
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, and g3 with Toggle Cell Reuse
---

# Skill: Board Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply glyph-specific transition rules to a 3x3 grid by reusing a toggle-cell operation for core state inversion.

## When to Use
- When a cell with any glyph (g1/g2/g3) is clicked
- When the task requires glyph-specific neighbor toggling after a base toggle

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I (row-major order)
- Each cell has a value (0 or 1) and a glyph (g1/g2/g3)
- The original board state must be used for simultaneous updates

## Workflow
1. **Identify the glyph** of the clicked cell
2. **Check the current value** (0 or 1) of the clicked cell before the click
3. **Apply base toggle**:
   ```text
   [reuse skill: toggle-cell | when: cell clicked | provides: state inversion]
   ```
4. **Apply glyph-specific additional toggles**:
   - **g1**:
     - If value was 1: Toggle cell below (row+1, same column)
     - If value was 0: Toggle cell to the left (same row, column-1)
   - **g2**:
     - If value was 0: Toggle cell below (row+1, same column)
     - If value was 1: Toggle cell to the right (same row, column+1)
   - **g3**:
     - If value was 0: No additional toggle
     - If value was 1: Toggle cell to the right (same row, column+1)
5. **Clipping**: Ensure changes are clipped at board boundaries
6. **Simultaneous Updates**: Apply all changes based on the original board state before the click

## Verification
- Confirm the clicked cell's value has flipped via toggle-cell
- Validate glyph-specific additional toggles (if applicable)
- Ensure neighboring cells are modified only as per rules
- Validate that all updates occur simultaneously

## Constraints / Guardrails
- No boundary-specific effects (edges behave like interior cells)
- No cascading or chained interactions
- Only the clicked cell and specified neighbors are modified

## Output
- The clicked cell's value is inverted (0 ↔ 1) via toggle-cell
- Glyph-specific additional toggles applied to designated neighbors (if applicable)
- All other cells remain in their original state
