---
name: state-prediction-p04-h16
description: |
  Skill for P04: Transition Rules for Glyphs g1, g2, and g3 with flipped cell reuse
---

# Skill for P04: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply transition rules for glyphs g1, g2, and g3, reusing a standardized cell-flipping operation.

## When to Use
When handling transition rules for glyphs g1, g2, or g3 in the P04 task.

## Inputs / Expected Context
- The clicked cell's glyph type (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the board

## Workflow
1. **For g1 cells**:  
   [reuse skill: flip-cell-value | when: clicking g1 cell | provides: toggle cell value]  
   Leave all neighboring cells unchanged.  

2. **For g2 cells**:  
   [reuse skill: flip-cell-value | when: clicking g2 cell | provides: toggle cell value]  
   Toggle the cell to the right (if within bounds).  

3. **For g3 cells**:  
   [reuse skill: flip-cell-value | when: clicking g3 cell | provides: toggle cell value]  
   (Rule remains unknown; no action defined)  

## Verification
- Confirm the clicked cell's value is toggled as expected.  
- Ensure neighbors are modified only as per glyph-specific rules.  

## Constraints / Guardrails
- Only affects the clicked cell and its explicitly defined neighbors.  
- Does not interact with neighbors unless specified by glyph rules.  
- Applies to all glyph types (g1, g2, g3)

## Output
The clicked cell's value is toggled, and neighbors are modified according to glyph-specific rules.
