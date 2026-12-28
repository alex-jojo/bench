---
name: state-prediction-p09-h01
description: |
  Flips clicked cells with specialized neighbor rules, delegating base flip to cell-flip-base
---

# State Prediction Skill for P09

## Purpose  
Handles cell flips with specialized neighbor rules, delegating core flip operation to a base skill.

## When to Use  
- When a cell is clicked and the goal is to flip its state with potential neighbor modifications.  
- As a specialized implementation building on a foundational cell-flip skill.

## Inputs / Expected Context  
- A cell with a defined glyph (g1, g2, or g3).  
- The cell's current value (0 or 1).  
- Neighbor cells' original values for glyph-specific rules.

## Workflow  
1. Identify the clicked cell's glyph and its original value.  
2. [reuse skill: cell-flip-base | when: cell clicked | provides: base cell flip]  
3. Apply glyph-specific neighbor modifications based on original values.  

## Verification  
- Confirm the clicked cell's value has toggled (0→1 or 1→0).  
- Verify neighbor modifications match glyph-specific rules.  

## Constraints / Guardrails  
- Base flip operation (cell-flip-base) applies to all glyphs.  
- Neighbor modifications are glyph-specific and not handled by the base skill.  
- Assumes valid cell boundaries and original neighbor values.  

## Output  
The clicked cell's value is flipped (0→1 or 1→0), with neighbor modifications applied according to glyph-specific rules.
