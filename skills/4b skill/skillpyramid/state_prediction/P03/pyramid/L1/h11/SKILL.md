---
name: state-prediction-p03-h11
description: |
  Skill Output
---

# Cell Value Flip for Glyph-Based State Transitions

## Purpose  
Handle state transitions for glyph-based cell clicks, applying cell value flips and neighbor effects based on glyph type and cell value.

## When to Use  
- When a cell is clicked and its value needs to be toggled (0 ↔ 1).  
- When neighbor cells require conditional flipping based on glyph and original values.  
- [reuse skill: cell-value-flip | when: cell clicked | provides: value flip]

## Inputs / Expected Context  
- The clicked cell's current value (0 or 1).  
- The cell's glyph (g1, g2, or g3) for determining neighbor rules.  
- The original board state for neighbor calculations.

## Workflow  
1. **For g1**:  
   - If the clicked cell is **0**, [reuse skill: cell-value-flip | when: clicked cell is 0 | provides: flip value], and leave neighbors unchanged.  
   - If the clicked cell is **1**, [reuse skill: cell-value-flip | when: clicked cell is 1 | provides: flip value], and for each neighbor:  
     - If the neighbor is **0**, set it to **1**.  
     - If the neighbor is **1**, leave it as **1**.  

2. **For g2**:  
   - If the clicked cell is **1**, [reuse skill: cell-value-flip | when: clicked cell is 1 | provides: flip value], and for each neighbor:  
     - If the neighbor is **0**, set it to **1**.  
     - If the neighbor is **1**, leave it as **1**.  

3. **For g3**:  
   - If the clicked cell is **0**, [reuse skill: cell-value-flip | when: clicked cell is 0 | provides: flip value].  
   - If the clicked cell is **1**, no rule is observed in the provided data.  

## Verification  
- Confirm the clicked cell's value flips (0 ↔ 1) as specified.  
- Ensure neighbor cells are updated according to the glyph's rules.  
- Validate that no unintended changes occur to non-affected cells.

## Constraints / Guardrails  
- Applies to g1, g2, and g3 glyphs with distinct neighbor rules.  
- Assumes the clicked cell is within board bounds.  
- Does not handle edge cases beyond the provided evidence.  

## Output  
The clicked cell's value is flipped (0 ↔ 1) according to glyph-specific rules, with neighbors modified as defined by the glyph's transition logic.
