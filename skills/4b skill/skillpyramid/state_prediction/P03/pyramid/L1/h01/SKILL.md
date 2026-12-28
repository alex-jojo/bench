---
name: state-prediction-p03-h01
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Define state-transition rules for glyphs g1, g2, and g3, delegating core flipping logic to a reusable component.

## When to Use  
- When a cell with glyph g1, g2, or g3 is clicked.  
- As a base skill for higher-level skills handling neighbor interactions.

## Inputs / Expected Context  
- The clicked cell's current value (0 or 1).  
- The cell's glyph (g1, g2, or g3) for identification.  

## Workflow  
1. Identify the glyph of the clicked cell (g1, g2, or g3).  
2. [reuse skill: cell-value-flip | when: clicking g1 | provides: flip cell value]  
3. [reuse skill: cell-value-flip | when: clicking g2 | provides: flip cell value]  
4. [reuse skill: cell-value-flip | when: clicking g3 | provides: flip cell value]  
5. No neighbor changes are triggered unless explicitly defined by a stencil (not observed in this instance).  

## Verification  
- Confirm the cell's value has flipped (0 ↔ 1) after the operation.  
- Ensure no unintended changes to neighboring cells.  

## Constraints / Guardrails  
- Applies to all glyphs (g1, g2, g3) uniformly.  
- Does not handle neighbor interactions or boundary conditions.  
- Assumes the clicked cell is within board bounds.  

## Output  
The clicked cell's value is flipped (0 ↔ 1), with no changes to neighboring cells.
