---
name: state-prediction-p11-h07
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base-cell-flip reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Implement state transitions for glyphs g1, g2, and g3, delegating base cell flips to a reusable skill.

## When to Use  
When a cell is clicked and specific glyph-based rules apply.

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. [reuse skill: base-cell-flip | when: cell clicked | provides: value toggle]  
2. Identify the clicked cell's glyph.  
3. Check its original value (0 or 1).  
4. Apply the rule:  
   - **g1**: [reuse skill: base-cell-flip | when: clicking g1 | provides: flip the cell] and set all neighbors that were 1 to 0.  
   - **g2/g3**: [reuse skill: base-cell-flip | when: clicking g2/g3 | provides: flip the cell] and leave neighbors unchanged.  
5. Simultaneously update all cells based on the original board state.  

## Verification  
Confirm the clicked cell's value has toggled (0 ↔ 1) and no neighbors have been modified for g2/g3. For g1, ensure neighbors that were 1 are set to 0.  

## Constraints / Guardrails  
- No neighbor cells are affected by the flip (except for g1's neighbor rule).  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Boundary cells (edges of the board) are treated as having no neighbors.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with no changes to adjacent cells for g2/g3. For g1, neighbors that were 1 are set to 0.
