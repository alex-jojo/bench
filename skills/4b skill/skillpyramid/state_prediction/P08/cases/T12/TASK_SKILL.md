# Predict Glyph g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell (H) with an initial value of 0, applying transition rules for the clicked cell and its neighbors.

## Possible Strategies
1. **Identify the clicked cell** (H) and confirm its glyph (g3).  
2. **Check the clicked cell's original value** (0) before the click.  
3. **Apply the cell-flip-atomic skill** to flip the clicked cell's value (0 → 1).  
4. **Ensure no neighboring cells are modified** (clipped at boundaries, no chained clicks).  

## Retrieved Lessons
- **cell-flip-atomic**: Flips the clicked cell's value (0 ↔ 1) without modifying neighbors.  
- **state-prediction-p08-h20**: Glyph-specific rules for g1, g2, g3 use cell-flip-atomic for transitions.  
- **state-prediction-p08-h09**: Neighbors are clipped at boundaries and not modified.  

## Execution Checklist
1. **Locate the clicked cell** (H, row 3, column 2) and confirm its glyph is g3.  
2. **Verify the clicked cell's value** is 0 (from the initial board state: `010001001`).  
3. **Flip the clicked cell's value** to 1 using the cell-flip-atomic skill.  
4. **Confirm no neighbors are modified** (G and I remain unchanged).  
5. **Compute the new board state** as `010001011`.  

## Cautions
- Ensure the clicked cell's value is correctly identified (0 in this case).  
- Handle boundary effects: no cells below row 3 or to the right of column 3 are modified.  
- Apply rules simultaneously using the original board state (before the click).  
- No neighbor-based rules or stencils are applied for g3 in this scenario.  

Current observations and environment feedback always override this skill.