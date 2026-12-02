---
name: state-prediction-p01-h08
description: |
  Skill for Transition Rules of Glyphs g1, g2, and g3 using cell toggle
---

# Skill for Transition Rules of Glyphs g1, g2, and g3

## Purpose
Apply glyph-specific transition rules for g1, g2, and g3 cells, using a reusable cell toggle operation.

## When to Use
When handling state transitions for cells with glyphs g1, g2, or g3, following their distinct interaction patterns.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current state (0 or 1)
- The original board state before the click

## Workflow
1. **For g1/g3:**  
   [reuse skill: cell-toggle-rule | when: clicking g1/g3 cell | provides: toggle cell value]  
   - Toggle the clicked cell's state (0 ↔ 1) using the original board state.  
   - Leave all other cells unchanged.  

2. **For g2:**  
   [reuse skill: cell-toggle-rule | when: clicking g2 cell | provides: toggle cell value]  
   - Toggle the clicked cell's state (0 ↔ 1) using the original board state.  
   - If the cell has a right neighbor (within bounds), toggle the neighbor's state (0 ↔ 1) using the original board state.  

3. **Simultaneous Updates:**  
   - Apply all changes based on the original board state before the click.  

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1) for g1/g3.  
- For g2, confirm the clicked cell and its right neighbor (if exists) have flipped values.  
- Ensure all other cells remain unchanged.  

## Constraints / Guardrails
- **No neighbor effects**: Only the clicked cell and its right neighbor (for g2) are modified.  
- **State independence**: The toggle applies regardless of the cell's initial value (0 or 1).  
- **Boundary behavior**: Right neighbor toggling is skipped if the cell is at the rightmost column.  

## Output
The clicked cell's value is inverted (0 ↔ 1), and its right neighbor (if exists) is also inverted for g2. All other cells remain unchanged.
