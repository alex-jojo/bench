---
name: state-prediction-p03-h11
description: |
  Skill for Glyph Transitions in P03 with reusable toggle operation
---

# Skill for Glyph Transitions in P03

## Purpose
Applies glyph-specific toggle rules using a shared cell-value toggle operation for consistent behavior across different glyphs.

## When to Use
- When handling glyph transitions in the P03 task
- When a cell with any glyph (g1/g2/g3) is clicked

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the clicked cell** and its current value (0 or 1)
2. [reuse skill: toggle-cell-value | when: cell clicked | provides: basic value toggle]
3. **Determine glyph type** and apply specific neighbor toggles based on the original cell state:
   - **For g1**:
     - If original value was 0: Toggle itself and adjacent cells (left, right, above, below)
     - If original value was 1: Toggle itself and the cell to the right
   - **For g2**:
     - If original value was 1: Toggle itself and the cell to the left
   - **For g3**:
     - If original value was 0: Toggle itself and the cell to the right
4. **Apply all changes simultaneously** using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Validate glyph-specific neighbor toggles match the original rules
- Ensure no other cells have been modified unintentionally

## Constraints / Guardrails
- **Boundary handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are considered
- **State preservation**: All changes are applied based on the board state before the click
- **No chained effects**: Only the specified neighbor toggles are applied

## Output
- The clicked cell's value is flipped (0 ↔ 1)
- Glyph-specific neighbor cells are toggled according to the defined rules
- All other cells remain unchanged
