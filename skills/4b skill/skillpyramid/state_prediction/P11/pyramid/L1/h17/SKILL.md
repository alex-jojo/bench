---
name: state-prediction-p11-h17
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base flip reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Apply standardized cell-flip behavior for glyphs g1, g2, and g3, with specialized neighbor rules for g1.

## When to Use  
When a cell is clicked and glyph-specific rules apply.

## Inputs / Expected Context  
- A cell with any glyph (g1, g2, g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. Identify the clicked cell's glyph.  
2. Check its original value (0 or 1).  
3. [reuse skill: base-cell-flip | when: any glyph | provides: cell flip]  
4. For glyph `g1`:  
   - If the clicked cell was **1**, flip adjacent cells that were **1** (→ 0).  
   - If the clicked cell was **0**, leave neighbors unchanged.  
5. Apply changes simultaneously using the original board state.  
6. Clip at boundaries and leave non-adjacent cells unchanged.  

## Verification  
Confirm the clicked cell's value has toggled (0 ↔ 1) and neighbor changes match glyph-specific rules.  

## Constraints / Guardrails  
- Base flip applies uniformly to all glyphs.  
- Neighbor rules for `g1` are applied only when the clicked cell was **1**.  
- Boundary cells (edges of the board) are treated as having no neighbors.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with neighbor changes governed by glyph-specific rules.
