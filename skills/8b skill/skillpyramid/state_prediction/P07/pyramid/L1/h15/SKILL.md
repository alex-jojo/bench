---
name: state-prediction-p07-h15
description: |
  Skill for P07: Transition Rules for Glyphs g1, g2, g3 with basic-flip reuse
---

# Skill for P07: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply transition rules for glyphs g1, g2, g3, reusing the basic-flip operation for self-flips.

## When to Use
- Clicking a button with glyph g1, g2, or g3
- Requires neighbor interaction rules for g3
- Basic-flip operation needed for self-flips

## Inputs / Expected Context
- Button glyph (g1, g2, or g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)

## Workflow
1. **For g3:**  
   - [reuse skill: state-prediction-p07-basic-flip | when: clicked cell is g3 and value 1 | provides: self-flip]  
   - If the clicked cell (original value) is 1:  
     - Flip itself using basic-flip  
     - Flip left neighbor if it exists  
   - If the clicked cell is 0: no change  

2. **For g2:**  
   - [reuse skill: state-prediction-p07-basic-flip | when: clicked cell is g2 and value 1 | provides: self-flip]  
   - If the clicked cell (original value) is 1:  
     - Flip itself using basic-flip  
   - If the clicked cell is 0: no change  

3. **For g1:**  
   - No observable data. Rules remain undetermined.  

## Verification
- Confirm self-flips for g2 and g3 use basic-flip  
- Ensure left neighbor flips for g3 are applied  
- Validate operations use original board state  

## Constraints / Guardrails
- Only applies to g1, g2, g3 glyphs  
- g1 rules require further experimentation  
- Neighbor interactions are handled explicitly for g3  

## Output
- Updated board state with self-flips (g2/g3) via basic-flip  
- Left neighbor flips for g3 applied as per rules  
- g1 behavior remains undefined
