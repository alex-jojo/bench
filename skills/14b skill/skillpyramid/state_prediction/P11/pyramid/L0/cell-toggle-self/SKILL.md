---
name: cell-toggle-self
description: |
  Toggle the clicked cell's value (0↔1) independently of neighbors
---

# Cell Toggle Self  

## Purpose  
Provide a reusable atomic operation to flip the value of a clicked cell (0→1 or 1→0) without affecting any neighboring cells.  

## When to Use  
Whenever a glyph (g1, g2, g3) is clicked and the core behavior is to toggle the cell's value, regardless of its initial state or neighbor interactions.  

## Inputs / Expected Context  
- A board state with cells labeled 0 or 1  
- A clicked cell identified by its position (e.g., A, B, C, etc.)  
- No prior context about neighbor interactions  

## Workflow  
[reuse skill: cell-toggle-self | when: cell is clicked | provides: toggle value]  
1. Identify the clicked cell's current value (0 or 1).  
2. Invert the value: 0 becomes 1, 1 becomes 0.  
3. Update the cell's state with the new value.  
4. Leave all other cells unchanged.  

## Verification  
Confirm that the clicked cell's value has been flipped (0→1 or 1→0) and that no other cells were modified.  

## Constraints / Guardrails  
- Does not affect neighboring cells.  
- Assumes the board state is updated simultaneously using original values.  
- Not applicable for rules involving neighbor interactions.  

## Output  
The board state with the clicked cell's value toggled (0↔1), all other cells unchanged.
