---
name: state-prediction-p11-h14
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base flip delegation
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply glyph-specific state transitions by delegating the base cell flip to a reusable skill, with additional neighbor effects based on glyph type.

## When to Use
When a cell is clicked and glyph-specific neighbor rules need to be applied after a base cell flip.

## Inputs / Expected Context
- A cell with any glyph (g1, g2, g3).
- The cell's current value (0 or 1).
- The glyph type of the clicked cell.

## Workflow
1. Identify the glyph of the clicked cell (g1, g2, or g3).  
2. Check the current value of the clicked cell (0 or 1).  
3. [reuse skill: base-cell-flip | when: any glyph | provides: cell flip]  
4. Apply glyph-specific neighbor effects:  
   - **g1**: If 0 → flip to 1; flip right neighbor (H) from 0 to 1.  
   - **g2**: If 0 → flip to 1; flip left (D) and right (E) neighbors from 0 to 1.  
   - **g3**: If 0 → flip to 1; flip left neighbor (G) from 1 to 0.  
5. Apply changes simultaneously using the original board state.  
6. Clip at boundaries (e.g., no left/right neighbors for edge cells).  

## Verification
Confirm the clicked cell's value has toggled (0 ↔ 1) and neighbor effects match the glyph-specific rules.

## Constraints / Guardrails
- Base cell flip is delegated to `base-cell-flip` for uniformity.  
- Neighbor rules apply only when the clicked cell is 0.  
- Boundary cells are treated as having no neighbors.  
- No chained clicks or intermediate rewards.  

## Output
The clicked cell's value is flipped (0 ↔ 1), with neighbor effects applied based on the glyph type.
