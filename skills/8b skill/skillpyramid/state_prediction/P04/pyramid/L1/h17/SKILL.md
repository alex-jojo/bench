---
name: state-prediction-p04-h17
description: |
  Applies glyph-specific transition rules for g1, g2, and g3 cells using flip-cell-value
---

# Skill for P04: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules for g1, g2, and g3 cells, reusing the flip-cell-value operation for cell toggling.

## When to Use
When handling cell clicks in a 3x3 grid with glyphs g1, g2, and g3, following their respective transition rules.

## Inputs / Expected Context
- The current state of the grid (cells A-I) with values 0 or 1.
- The clicked cell's glyph (g1, g2, or g3) and its original value before the click.

## Workflow
1. **For g1/g2 cells**:  
   [reuse skill: flip-cell-value | when: clicking a g1 or g2 cell | provides: flipping the clicked cell]  
   - If the cell has a right neighbor, flip it as well.  
   - If the cell is on the right edge, skip the neighbor.  
2. **For g3 cells**:  
   [reuse skill: flip-cell-value | when: clicking a g3 cell | provides: flipping the clicked cell]  
   - No changes to neighbors.  

## Verification
- Confirm the clicked cell's value has toggled (0→1 or 1→0).  
- Ensure neighbors are only modified according to glyph-specific rules.  

## Constraints / Guardrails
- Only affects the clicked cell and its explicitly defined neighbors.  
- Respects grid boundaries (no out-of-bounds flips).  
- Does not handle neighbor interactions beyond glyph-specific rules.  

## Output
The grid state after applying the transition rules for the clicked cell.
