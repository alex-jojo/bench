# Predict G1 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell (button B), applying flip and neighbor rules based on the original board state.

## Possible Strategies
1. Identify the clicked cell (B) and confirm its original value (1).  
2. Apply g1 transition rules: flip the clicked cell (1→0) and no neighbor changes.  
3. Compute the new board state using the original values and neighbor_table.  

## Retrieved Lessons
- **cell-flip-operation**: Handles flipping the clicked cell (0↔1) and applies neighbor effects based on the glyph. For g1, no neighbors are affected.  
- **state-prediction-p10-h08**: Defines glyph-specific rules (g1/g2/g3) and delegates to cell-flip-operation for consistency.  

## Execution Checklist
- **Confirm clicked cell**: Button B (row 1, column 2) has glyph g1 and original value 1.  
- **Apply flip**: Flip B from 1→0.  
- **Check neighbors**: No neighbors are affected (g1 has no stencil).  
- **Update board**: Use original state (011100110) to compute new state (001100110).  

## Cautions
- Use original board values for all calculations.  
- Do not chain clicks or modify out-of-bounds neighbors.  
- For g1, ensure no neighbor effects are applied.  

Current observations and environment feedback always override this skill.