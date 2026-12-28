---
name: state-prediction-p03-h13
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Apply consistent cell value flipping rules for glyphs g1, g2, and g3, delegating core operations to a reusable base skill.

## When to Use  
- When a cell with any glyph (g1, g2, or g3) is clicked.  
- As a base skill for higher-level skills that handle glyph-specific logic.  

## Inputs / Expected Context  
- The clicked cell's current value (0 or 1).  
- The cell's glyph (g1, g2, or g3) for identification.  

## Workflow  
1. [reuse skill: cell-value-flip | when: any glyph click | provides: flip clicked cell value]  
2. Apply glyph-specific conditions if required by higher-level logic.  

## Verification  
- Confirm the clicked cell's value is flipped (0 ↔ 1) as per the base skill.  
- Ensure no unintended changes to neighboring cells.  

## Constraints / Guardrails  
- Delegates core flipping operation to "cell-value-flip".  
- Does not handle neighbor interactions or boundary conditions.  
- Assumes the clicked cell is within board bounds.  

## Output  
The clicked cell's value is flipped (0 ↔ 1) via the base skill, with glyph-specific logic applied as needed.
