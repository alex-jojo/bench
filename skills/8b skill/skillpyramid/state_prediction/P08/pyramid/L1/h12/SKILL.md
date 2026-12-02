---
name: state-prediction-p08-h12
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3 with Reused Toggle Operation
---

# Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define transition rules for glyphs g1, g2, and g3 based on their state and position, using a reusable toggle operation.

## When to Use
- When handling cell transitions for glyphs g1, g2, or g3
- As part of state prediction tasks for the 3x3 grid

## Inputs / Expected Context
- The current state of the 3x3 grid (cells A-I)
- The glyph type (g1, g2, or g3) of the clicked cell
- The cell's value (0 or 1) before the click
- The cell's position on the 3x3 grid

## Workflow
1. **For g1**:  
   - [reuse skill: toggle-cell-value | when: g1 cell is clicked as 1 | provides: toggles the clicked cell's value]  
   - If the cell is 0, do nothing.  

2. **For g2**:  
   - [reuse skill: toggle-cell-value | when: g2 cell is clicked | provides: toggles the clicked cell's value]  

3. **For g3**:  
   - [reuse skill: toggle-cell-value | when: g3 cell is clicked | provides: toggles the clicked cell's value]  
   - If the cell was 0, toggle the cell to the right (if within bounds).  
   - If the cell was 1, toggle the cell to the right (if within bounds).  

## Verification
- Confirm the clicked cell's value is toggled according to its glyph's rule
- Ensure neighboring cells are only modified as specified
- Validate that the grid state is updated simultaneously using the original board

## Constraints / Guardrails
- Does not affect cells outside the 3x3 grid
- Does not trigger chained clicks
- Preserves original behavior for glyph-specific rules

## Output
The grid state is updated according to the transition rules for the clicked glyph.
