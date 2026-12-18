---
name: state-prediction-p03-h16
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, g3 with Reused Toggle Operation
---

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific toggle rules to cells, reusing a core toggle operation for the clicked cell.

## When to Use
When applying transition rules for glyphs g1, g2, or g3, leveraging a shared toggle operation for the clicked cell.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the board

## Workflow
1. **For g1:**  
   [reuse skill: toggle-cell | when: clicking a g1 cell | provides: toggle the cell]  
   Toggle the cell's **left and right neighbors**.  

2. **For g2:**  
   [reuse skill: toggle-cell | when: clicking a g2 cell | provides: toggle the cell]  

3. **For g3:**  
   [reuse skill: toggle-cell | when: clicking a g3 cell | provides: toggle the cell]  

4. Apply all changes simultaneously using the original board state.

## Verification
Confirm the clicked cell's value is toggled and neighbors are updated according to glyph-specific rules. Validate that only the clicked cell is directly modified by the toggle operation.

## Constraints / Guardrails
- Neighbor toggles are only applied for g1.  
- Boundary cells with no neighbors are unaffected.  
- The toggle operation is applied simultaneously for all cells.  

## Output
The clicked cell's value is toggled, and neighbors are updated according to glyph-specific rules (left/right for g1, none for g2/g3).
