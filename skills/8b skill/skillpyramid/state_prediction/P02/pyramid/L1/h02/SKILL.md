---
name: state-prediction-p02-h02
description: |
  Skill for P02: Transition Rules for Glyphs g1, g2, g3 with shared toggle operation
---

# Skill for P02: Transition Rules for Glyphs g1, g2, g3

## Purpose
Define transition rules for glyphs g1, g2, and g3, using a shared toggle operation for base cell flips.

## When to Use
When applying transition rules to cells with glyphs g1, g2, or g3 in the P02 task.

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)
- The glyph type (g1, g2, or g3)

## Workflow
1. **For g1/g2**:  
   [reuse skill: toggle-cell | when: cell is g1 or g2 | provides: base toggle]  
   Flip the clicked cell's value (0→1 or 1→0).  
2. **For g3**:  
   - Flip the clicked cell's value (0→1 or 1→0).  
   - If the clicked cell is 1, flip its right neighbor (if it exists).  
3. **Boundary Handling**: Neighbors outside the board are ignored.

## Verification
- Confirm the clicked cell's value has changed for g1/g2.  
- Verify the clicked cell's value and right neighbor (if applicable) for g3.  
- Ensure no other cells are modified.

## Constraints / Guardrails
- No boundary-specific behavior for base toggle.  
- Neighbor flips for g3 only occur when the cell is 1.  
- Applies simultaneously to all cells in the board state.

## Output
- For g1/g2: Clicked cell's value is inverted (0↔1) with no neighbor changes.  
- For g3: Clicked cell's value is inverted, and its right neighbor (if exists) is also inverted if the cell was 1.
