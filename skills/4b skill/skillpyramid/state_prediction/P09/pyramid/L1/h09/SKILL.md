---
name: state-prediction-p09-h09
description: |
  When to use state-prediction-p09-h09.
---

# Skill: Button Click Transition Rules for g1, g2, g3

## Purpose  
Delegates core cell-flip operation to foundational skill for glyph-specific transitions.

## When to Use  
- When a cell is clicked and the goal is to flip its state independently of neighbors.  
- As a foundational operation for higher-level skills that require cell toggling.  

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  

## Workflow  
1. [reuse skill: cell-flip-base | when: cell clicked with glyph g1/g2/g3 | provides: flip clicked cell value]  
2. The cell's value flips (0 → 1 or 1 → 0).  
3. No neighboring cells are modified.  

## Verification  
- Confirm the clicked cell's value has toggled (0→1 or 1→0).  
- Ensure no neighboring cells have been modified.  

## Constraints / Guardrails  
- No neighbor modifications are applied.  
- Applies to all glyphs (g1, g2, g3) regardless of their specific rules.  
- Assumes the clicked cell is within bounds and has no out-of-range neighbors.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0), with no changes to neighboring cells.
