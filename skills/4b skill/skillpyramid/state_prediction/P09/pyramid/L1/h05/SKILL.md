---
name: state-prediction-p09-h05
description: |
  State-Transition Rules for Glyphs g1, g2, and g3 with base cell-flip reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies specific state transitions for glyphs g1, g2, and g3, leveraging a foundational cell-flip operation for core toggling.

## When to Use  
- When a cell with glyph g1, g2, or g3 is clicked and the goal is to apply glyph-specific state transitions.  
- As a specialized skill building on the base cell-flip operation for higher-level state prediction.

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  
- Original board state for neighbor calculations.

## Workflow  
1. Identify the clicked cell's glyph and its original value.  
2. [reuse skill: cell-flip-base | when: glyph and value | provides: cell flip] to toggle the clicked cell.  
3. Apply glyph-specific neighbor rules based on the original board state:  
   - **g1 (0):** Flip neighbors using neighbor_table (00 → 1, 01 → 1, 10 → 1, 11 → 0).  
   - **g1 (1):** Flip neighbors (11 → 0).  
   - **g2 (0):** Flip neighbors (00 → 1, 01 → 1).  
   - **g3 (0):** Flip neighbors (01 → 1, 00 → 0).  
4. Update all cells simultaneously using the original board state.  
5. Clip at boundaries and ignore cells not in the stencil.  

## Verification  
- Confirm the clicked cell's value has toggled (0→1 or 1→0).  
- Ensure neighbor modifications align with glyph-specific rules.  
- Verify all cells are updated simultaneously using the original state.  

## Constraints / Guardrails  
- Neighbors are modified only according to glyph-specific rules.  
- Assumes the clicked cell is within bounds and has valid neighbors.  
- Base cell-flip operation handles core toggling without neighbor effects.  

## Output  
The clicked cell's value is toggled (0→1 or 1→0) with glyph-specific neighbor modifications applied.
