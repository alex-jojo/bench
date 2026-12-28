---
name: state-prediction-p03-h14
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Define state transitions for glyph-based cell interactions, delegating core cell-flip operations to a reusable component.

## When to Use  
- When implementing state transitions for glyphs g1, g2, and g3.  
- As a base for higher-level skills that handle neighbor effects.  

## Inputs / Expected Context  
- The clicked cell's current value (0 or 1).  
- The cell's glyph (g1, g2, or g3) for identification.  
- Original values of neighboring cells.  

## Workflow  
1. [reuse skill: cell-value-flip | when: clicked cell is g1 or g2 | provides: flip clicked cell]  
2. For g1:  
   - Neighbors flip if their original value is 0 (0→1).  
   - Neighbors remain unchanged if their original value is 1 (1→1).  
3. For g2:  
   - Neighbors flip if their original value is 1 (1→0).  
   - Neighbors remain unchanged if their original value is 0 (0→0).  
4. For g3:  
   - No rules established; requires further observations.  

## Verification  
- Confirm the clicked cell's value has flipped (0 ↔ 1) via the reused skill.  
- Verify neighbor transformations match expected patterns for g1/g2.  
- Ensure no unintended changes to non-affected cells.  

## Constraints / Guardrails  
- Delegates core cell-flip logic to "cell-value-flip".  
- Applies neighbor rules specifically for g1 and g2.  
- Assumes valid board boundaries and glyph types.  

## Output  
- Flipped clicked cell value (0 ↔ 1).  
- Neighbor transformations based on glyph type and original values.  
- No changes for g3 due to insufficient data.
