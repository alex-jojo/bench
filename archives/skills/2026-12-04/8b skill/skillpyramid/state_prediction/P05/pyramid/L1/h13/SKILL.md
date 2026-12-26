---
name: state-prediction-p05-h13
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with g2-toggle reuse
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply transition rules for glyphs g1, g2, g3 using atomic operations, including a reusable g2-toggle skill.

## When to Use
- Clicking a cell with glyph g1, g2, or g3 in the 3x3 grid.
- Requires knowledge of the cell's state (0 or 1) before the click.

## Inputs / Expected Context
- A cell identifier (A-I) and its current state (0 or 1).
- The grid state before any clicks in the current step.

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's state** (0 or 1) before the click.  
3. **Apply the rule**:  
   - **For g1**:  
     If the cell was **0**, toggle the cell and its adjacent cells (up, down, left, right).  
     If the cell was **1**, toggle only the cell itself.  
   - **For g2**:  
     [reuse skill: state-prediction-p05-g2-toggle | when: clicking a g2 cell | provides: toggles the g2 cell regardless of state]  
     If the cell was **0**, toggle its adjacent cells (up, down, left, right).  
   - **For g3**:  
     If the cell was **0**, toggle the cell and its adjacent cells (up, down, left, right).  
     If the cell was **1**, toggle only the cell itself.  
4. **Simultaneously update all affected cells** using the original board state.  
5. **Clip at board boundaries** (e.g., no left neighbor for column 1).  

## Verification
- Confirm the clicked cell's state and adjacent cells (if applicable) have been updated according to the glyph's rule.  
- Ensure no other cells were modified unintentionally.  

## Constraints / Guardrails
- Only applicable to cells with glyphs g1, g2, or g3.  
- No effects on neighboring cells or other glyphs (g1, g3) unless specified.  
- Assumes no chained interactions or delayed effects.  

## Output
- Updated grid state with the clicked cell and its neighbors (if applicable) toggled based on the glyph's rule.
