---
name: state-prediction-p03-h20
description: |
  Skill for P03: Transition Rules for Glyphs g1, g2, g3 with cell toggle reuse
---

# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a reusable cell toggle capability for all glyphs.

## When to Use
When applying transition rules for glyphs g1, g2, and g3 in the P03 task, using a shared cell toggle capability.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the 3x3 board

## Workflow
1. **For g1:**  
   [reuse skill: toggle-cell | when: clicking g1 cell | provides: toggle clicked cell]  
   Toggle the cell to the right (same row) and the cell directly below (same column).  
   - If at board edge, clip boundaries and skip unaffected cells.  

2. **For g2:**  
   [reuse skill: toggle-cell | when: clicking g2 cell | provides: toggle clicked cell]  
   No neighbor interactions.  

3. **For g3:**  
   [reuse skill: toggle-cell | when: clicking g3 cell | provides: toggle clicked cell]  
   No neighbor interactions.  

## Verification
Confirm the clicked cell's value is toggled using the original board state.  
Verify neighbor interactions match the glyph-specific rules.  

## Constraints / Guardrails
- Only affects the clicked cell and its explicitly defined neighbors.  
- Neighbor interactions are glyph-specific and not part of the shared toggle operation.  
- Applies simultaneously with other cell updates using the original board state.  

## Output
The clicked cell's value is toggled (0 ↔ 1), with glyph-specific neighbor updates applied.
