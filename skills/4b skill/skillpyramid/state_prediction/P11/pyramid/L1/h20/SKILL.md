---
name: state-prediction-p11-h20
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base-cell-flip reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Apply glyph-specific state transition rules with a reusable base cell flip operation.

## When to Use  
When a cell is clicked and glyph-specific rules apply (g1, g2, g3).

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. **For any click:**  
   - Determine the glyph of the clicked cell.  
   - Check its original value (0 or 1).  
   - Apply the rule for the glyph based on its original value.  
   - [reuse skill: base-cell-flip | when: any glyph | provides: flip clicked cell (0 ↔ 1)]  
   - For **g1**, flip all neighbors (if applicable).  
   - For **g2** and **g3**, no neighbor changes.  

2. **Neighbor Updates:**  
   - For **g1**, neighbors are flipped based on their original values.  
   - For **g2** and **g3**, no neighbor changes.  

3. **Terminal Goal Check:**  
   - After all clicks, compare the final board to the goal.  
   - Reward **1** if the final state matches the goal; **0** otherwise.  

## Verification  
Confirm the clicked cell's value has toggled (0 ↔ 1) and no neighbors have been modified, except for g1's neighbor flips.

## Constraints / Guardrails  
- No neighbor cells are affected by the base-cell-flip.  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Boundary cells (edges of the board) are treated as having no neighbors.  
- g1's neighbor rules are applied only when the clicked cell is 0.  

## Output  
The clicked cell's value is flipped (0 ↔ 1) using base-cell-flip, with additional neighbor flips for g1 when applicable.
