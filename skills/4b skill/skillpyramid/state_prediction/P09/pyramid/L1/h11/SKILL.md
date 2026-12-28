---
name: state-prediction-p09-h11
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base cell-flip operation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies state transitions for glyphs g1, g2, and g3, delegating core cell-flip operations to a base skill.

## When to Use
- When a cell is clicked and the goal is to apply glyph-specific state transitions.
- As a specialized implementation building on a foundational cell-flip operation.

## Inputs / Expected Context
- A cell with a defined glyph (g1, g2, or g3).
- The cell's current value (0 or 1).
- The cell's position (row and column) for neighbor determination.

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Determine the stencil** based on the cell's position:  
   - **g1**: Right and down neighbors (if applicable).  
   - **g2**: Left and right neighbors (if applicable).  
   - **g3**: No neighbors.  
3. **Apply the rule**:  
   - [reuse skill: cell-flip-base | when: cell clicked | provides: flip clicked cell]  
   - For affected neighbors, use the neighbor_table based on the clicked cell's original state and the neighbor's original state.  
4. **Clip boundaries**: Ensure no out-of-bounds neighbors are processed.  

## Verification
- Confirm the clicked cell's value has toggled (0→1 or 1→0).  
- Ensure neighbor changes match the glyph-specific stencil rules.  
- Verify no out-of-bounds modifications occur.

## Constraints / Guardrails
- Neighbors are only modified according to the glyph's stencil.  
- The base cell-flip operation (cell-flip-base) handles all cell value toggling.  
- Assumes the clicked cell is within bounds and has no out-of-range neighbors.  

## Output
The clicked cell's value is flipped (0→1 or 1→0), with neighbor changes applied according to the glyph's stencil rules.
