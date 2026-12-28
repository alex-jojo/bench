---
name: state-prediction-p03-h02
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 (reuses cell-value-flip for core flipping logic)
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Implement state transitions for glyphs g1, g2, and g3 by reusing a standardized cell value flip operation.

## When to Use  
- When a cell with glyph g1, g2, or g3 is clicked.  
- As a component for higher-level skills that handle neighbor interactions.

## Inputs / Expected Context  
- The clicked cell's current value (0 or 1).  
- The cell's glyph (g1, g2, or g3) for identification.  
- Original board state for simultaneous updates.

## Workflow  
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the cell's current value** (0 or 1).  
3. [reuse skill: cell-value-flip | when: cell clicked and value needs toggling | provides: 0 ↔ 1 flip]  
4. **No neighbors are updated**.  
5. **Repeat** for subsequent clicks, ensuring all changes are applied simultaneously based on the original board state.  

## Verification  
- Confirm the cell's value has flipped (0 ↔ 1) via the reused skill.  
- Ensure no unintended changes to neighboring cells.  
- Validate that the flip operation respects glyph-specific rules (e.g., g1, g2, g3 all trigger same base behavior).

## Constraints / Guardrails  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Does not handle neighbor interactions or boundary conditions.  
- Assumes the clicked cell is within board bounds.  
- Reuse of cell-value-flip preserves uniform flipping behavior across all glyphs.

## Output  
The clicked cell's value is flipped (0 ↔ 1) via the reused skill, with no changes to neighboring cells.
