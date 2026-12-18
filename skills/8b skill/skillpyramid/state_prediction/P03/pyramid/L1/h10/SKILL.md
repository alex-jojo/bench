---
name: state-prediction-p03-h10
description: |
  Skill for Glyphs g1, g2, g3 with neighbor-specific rules using toggle-cell
---

# Glyph Rule Handler

## Purpose
Applies glyph-specific cell toggle rules using the atomic `toggle-cell` operation for g1, g2, and g3 glyphs.

## When to Use
[reuse skill: toggle-cell | when: glyph-specific cell toggle required | provides: glyph-aware cell updates]
When handling cell toggles for glyphs g1, g2, or g3 with neighbor-specific rules.

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The clicked cell's position on the board
- The original board state for simultaneous updates

## Workflow
1. **For g1**:  
   [reuse skill: toggle-cell | when: clicking a g1 cell | provides: toggle cell value]  
   - Toggle the clicked cell's value (0 ↔ 1).  
   - Leave all neighbors unchanged.  

2. **For g2**:  
   [reuse skill: toggle-cell | when: clicking a g2 cell with value 1 | provides: toggle cell and left neighbor]  
   - Toggle the clicked cell's value (0 ↔ 1).  
   - If the cell's value was 1, also toggle its left neighbor.  
   - If the cell's value was 0, only toggle the cell.  

3. **For g3**:  
   [reuse skill: toggle-cell | when: clicking a g3 cell | provides: toggle cell value]  
   - Toggle the clicked cell's value (0 ↔ 1).  
   - Leave all neighbors unchanged.  

## Verification
- Confirm the clicked cell's value is flipped (0 ↔ 1).  
- For g2 with value 1, verify the left neighbor's value is also flipped.  

## Constraints / Guardrails
- Only affects the clicked cell and its left neighbor for g2.  
- Applies simultaneously using the original board state.  
- No neighbor interactions for g1 and g3.  

## Output
- The clicked cell's value is toggled (0 ↔ 1).  
- For g2 with value 1, the left neighbor's value is also toggled.
