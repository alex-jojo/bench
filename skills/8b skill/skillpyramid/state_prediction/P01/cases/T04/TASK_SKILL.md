# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific transition rules to a clicked cell, considering its pre-click value and glyph type.

## Possible Strategies
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's pre-click value** (0 or 1).  
3. **Apply the glyph-specific rule**:  
   - For **g1** (value 0): Toggle the clicked cell using the `cell-toggle-rule` (0 → 1).  
   - For **g2** (value 0): Toggle the clicked cell and its right neighbor (if exists).  
   - For **g3** (value 1): Toggle the clicked cell and its left neighbor (if exists).  
4. **Simultaneously update all cells** using the original board state.  

## Retrieved Lessons
- **cell-toggle-rule**: Toggles the clicked cell's value (0 ↔ 1) without affecting neighbors.  
- **state-prediction-p01-h03**: For g1, clicking a 0-value cell toggles only itself.  
- **state-prediction-p01-h08**: For g2, clicking a 1-value cell toggles itself and its right neighbor.  

## Execution Checklist
- **Verify glyph**: Confirm the clicked cell is g1 (as per task instruction).  
- **Check pre-click value**: Ensure the clicked cell's value is 0 (as per task instruction).  
- **Apply rule**: Toggle the clicked cell (I) from 0 → 1. Leave all other cells unchanged.  
- **Simultaneous update**: Use the original board state (`111100100`) to calculate changes.  

## Cautions
- **No neighbor effects**: Only the clicked cell (I) is modified; no adjacent cells are toggled.  
- **Boundary behavior**: Since I is the rightmost cell (column 3), no right neighbor exists for g2 rules.  
- **State independence**: The toggle applies regardless of the cell's initial value (0 or 1).  

Current observations and environment feedback always override this skill.