---
name: state-prediction-p09-h18
description: |
  Applies state transition rules for glyphs g1, g2, and g3, using a reusable cell-flip base operation
---

# Skill: State-Transition Rules for Glyphs g1, g2, g3

## Purpose  
Applies state transition rules for cells with glyphs g1, g2, or g3, using a reusable base skill for core cell-flipping logic.

## When to Use  
- When resolving state transitions for cells with glyphs g1, g2, or g3.  
- As a composite skill that leverages a foundational cell-flipping operation.  

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  
- A sequence of clicks to process.  

## Workflow  
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. [reuse skill: cell-flip-base | when: a cell with glyph g1, g2, or g3 is clicked | provides: flips the clicked cell's value (0→1 or 1→0) with no neighbor modifications]  
4. **Repeat for all subsequent clicks** in the sequence, applying the same rule for each glyph.  

## Verification  
- Confirm the clicked cell's value has toggled (0→1 or 1→0).  
- Ensure no neighboring cells have been modified.  

## Constraints / Guardrails  
- No neighbor modifications are applied.  
- Applies to all glyphs (g1, g2, g3) regardless of their specific rules.  
- Assumes the clicked cell is within bounds and has no out-of-range neighbors.  
- Delegates complex neighbor logic to the base skill.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0), with no changes to neighboring cells.
