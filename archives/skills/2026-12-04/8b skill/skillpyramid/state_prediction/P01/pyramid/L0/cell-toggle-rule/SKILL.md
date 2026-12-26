---
name: cell-toggle-rule
description: |
  Toggles a cell's value (0 ↔ 1) without affecting neighbors
---

# Cell Toggle Rule

## Purpose
Toggle the clicked cell's state (0 ↔ 1) regardless of glyph type, with no neighbor effects observed in the provided trajectory.

## When to Use
When a cell is clicked and its value needs to be inverted (0 → 1 or 1 → 0) without modifying adjacent cells.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current state (0 or 1)

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's current value** (0 or 1) before the click.  
3. **Toggle the cell's value** (0 ↔ 1) using the original board state.  
4. **Leave all other cells unchanged** (no neighbor adjustments observed in the trajectory).  

## Verification
Confirm the clicked cell's value has flipped (0 → 1 or 1 → 0) while all other cells remain the same.

## Constraints / Guardrails
- **No neighbor effects**: This rule assumes no interactions with adjacent cells based on the provided evidence.  
- **State independence**: The toggle applies regardless of the cell's initial value (0 or 1).  
- **Boundary behavior**: No edge case handling is included, as the trajectory does not cover boundary interactions.  

## Output
The clicked cell's value is inverted (0 ↔ 1), and all other cells remain unchanged.

[reuse skill: cell-toggle-rule | when: cell toggle needed | provides: value inversion without neighbor effects]
