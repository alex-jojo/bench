---
name: state-prediction-p07-h05
description: |
  Skill that reuses base-cell-flip for core cell toggling and adds g2-specific neighbor handling.
---

# Skill for Glyph Transition Rules

## Purpose  
Applies base-cell-flip for toggling clicked cells, with additional handling for g2 glyph interactions.

## When to Use  
Any glyph (g1/g2/g3) is clicked, and the cell's state needs to be toggled. Special handling for g2 glyph.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  

## Workflow  
1. Identify the glyph of the clicked button.  
2. Check the clicked cell's state (0 or 1) before the click.  
3. [reuse skill: base-cell-flip | when: any glyph | provides: cell toggle]  
4. If the glyph is **g2** and the cell is **1**, toggle the cell's right neighbor (if it exists).  
5. Apply changes simultaneously using the original board state.  
6. Clip at boundaries and ignore out-of-bounds neighbors.  

## Verification  
Confirm the clicked cell's state flips (0 ↔ 1) and no neighbors are modified unless g2 is applied. Verify g2's right neighbor toggle when applicable.  

## Constraints / Guardrails  
- Base-cell-flip applies to all glyphs (g1/g2/g3).  
- g2's right neighbor toggle only applies when the cell is 1.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0 ↔ 1), with no changes to neighbors unless g2 is applied.
