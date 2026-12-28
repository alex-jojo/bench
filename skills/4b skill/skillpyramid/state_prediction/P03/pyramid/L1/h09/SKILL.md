---
name: state-prediction-p03-h09
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 (uses cell-value-flip for core flipping)
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Implement state transitions for glyphs g1, g2, and g3, delegating core flipping to a lower-level skill.

## When to Use  
- When handling state transitions for glyphs g1, g2, and g3.  
- As a composite skill that builds on a base flipping operation.

## Inputs / Expected Context  
- The clicked cell's current value (0 or 1).  
- The cell's glyph (g1, g2, or g3).  
- The cell's position and neighbor relationships.

## Workflow  
1. Check the clicked cell's original value.  
2. [reuse skill: cell-value-flip | when: clicked cell is 1 | provides: flipped value]  
3. For g1: If the cell has a right neighbor, flip it only if the neighbor is 0.  
4. For g2: No neighbor interactions.  
5. For g3: No neighbor interactions.  

## Verification  
- Confirm the clicked cell's value has flipped (0 ↔ 1) using the base skill.  
- Ensure neighbor effects are applied only when specified by the glyph's rules.  

## Constraints / Guardrails  
- Delegates core flipping to cell-value-flip for consistency.  
- Preserves glyph-specific neighbor interactions.  
- Assumes the clicked cell is within board bounds.  

## Output  
State transitions for glyphs g1, g2, and g3, with core flipping handled by the base skill.
