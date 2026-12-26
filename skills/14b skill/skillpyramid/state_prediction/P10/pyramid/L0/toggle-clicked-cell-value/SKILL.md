---
name: toggle-clicked-cell-value
description: |
  Toggle the clicked cell's value (0 ↔ 1) without affecting neighbors for any glyph
---

# Toggle Clicked Cell Value  

## Purpose  
Provide a reusable atomic operation to flip the value of a clicked cell (0 ↔ 1) without modifying neighboring cells, applicable to all glyphs (g1, g2, g3).  

## When to Use  
When a cell is clicked, and the goal is to toggle its value exclusively, regardless of its original state (0 or 1).  

## Inputs / Expected Context  
- A board state with cells labeled 0 or 1.  
- A clicked cell identified by its position (row, column) and glyph type (g1, g2, g3).  

## Workflow  
1. Identify the clicked cell's original value (0 or 1) from the pre-click board state.  
2. Flip the value of the clicked cell (0 → 1 or 1 → 0).  
3. Leave all neighboring cells unchanged.  
4. Apply changes simultaneously using the original board state to avoid chained effects.  

## Verification  
- Confirm that only the clicked cell's value has changed.  
- Ensure no neighboring cells were modified.  

## Constraints / Guardrails  
- Does not handle neighbor interactions; assumes no chained or conditional effects.  
- Only applies to single-cell toggling; does not support glyph-specific neighbor rules.  

## Output  
- Updated board state with the clicked cell's value flipped (0 ↔ 1). No other changes.

[reuse skill: toggle-clicked-cell-value | when: cell toggle requested | provides: atomic cell value flip]
