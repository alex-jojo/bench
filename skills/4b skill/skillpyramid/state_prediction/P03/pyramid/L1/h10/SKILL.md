---
name: state-prediction-p03-h10
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Define state transitions for glyphs g1, g2, and g3 based on click behavior and original cell states.

## When to Use  
- When a cell is clicked and its glyph determines the transition rules.  
- As a foundational skill for higher-level board-level state prediction.

## Inputs / Expected Context  
- The clicked cell's original value (0 or 1).  
- The cell's glyph (g1, g2, or g3) for determining transition rules.  
- The cell's position on the 3x3 board for neighbor identification.

## Workflow  
1. **For g1:**  
   [reuse skill: cell-value-flip | when: g1 clicked | provides: self-flip]  
   - Clicking a g1 cell flips its value (0 ↔ 1) independently of neighbors.  

2. **For g2:**  
   - Check the clicked cell's original value:  
     [reuse skill: cell-value-flip | when: g2 clicked | provides: self-flip]  
     - If original value is **1**:  
       - Flip the clicked cell (via cell-value-flip).  
       - Flip **left** and **down** neighbors (as per neighbor rules).  
     - If original value is **0**:  
       - Flip the clicked cell (via cell-value-flip).  
       - No neighbor changes.  

3. **For g3:**  
   [reuse skill: cell-value-flip | when: g3 clicked | provides: self-flip]  
   - Clicking a g3 cell flips its value (0 ↔ 1) independently of neighbors.  

## Verification  
- Confirm the clicked cell's value flips (0 ↔ 1) as per glyph rules.  
- Ensure neighbor flips occur only when explicitly required by glyph rules.  
- Validate that no unintended changes propagate beyond the defined stencil.

## Constraints / Guardrails  
- Applies to all glyphs (g1, g2, g3) as per their specific rules.  
- Neighbor flips are limited to the specified stencils (e.g., left, down).  
- Assumes the clicked cell is within board bounds and has valid neighbors.  

## Output  
The board state updates according to glyph-specific rules, with precise control over self-flips and neighbor interactions.
