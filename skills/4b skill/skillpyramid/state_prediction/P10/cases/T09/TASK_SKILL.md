# Predict G2 Click Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on a 3x3 grid, applying transition rules for glyph g2 when the clicked cell's value is 1.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its glyph (g2).  
2. Check the clicked cell's value (1) before the click.  
3. Apply the transition rules for g2: flip the clicked cell's value (1→0) and leave all neighbors unchanged.  
4. Update the board using the original state before the click.  

## Retrieved Lessons
- **cell-flip-operation**: Handles cell flipping and neighbor effects. For g2, no neighbors are affected.  
- **state-prediction-p10-h09**: Delegates to cell-flip-operation for glyph-specific transitions.  

## Execution Checklist
- **Identify glyph**: Confirm the clicked cell (F) has glyph g2.  
- **Check cell value**: Verify the clicked cell's original value is 1.  
- **Apply flip rule**: Flip the clicked cell's value from 1 to 0.  
- **Verify neighbors**: Ensure no neighbors are modified (per g2 rules).  
- **Update board**: Use the original board state (101011001) to compute the new state (101010001).  

## Cautions
- Neighbor_table entries are not provided, so rely on the problem's rules for stencil application.  
- For g2, no neighbors are affected, so no changes to adjacent cells (up, down, left, right).  
- Current observations and environment feedback always override this skill.