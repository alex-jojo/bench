# Predict Glyph g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 1, applying transition rules to the clicked cell and its neighbors using the neighbor_table.

## Possible Strategies
1. Identify the glyph of the clicked cell (g3).  
2. Retrieve transition rules for g3: flip the clicked cell regardless of its value, with no neighbor effects.  
3. Apply the rule to the clicked cell (value 1 → 0).  
4. Leave all neighbors unchanged.  
5. Generate the new board state using the original board and the updated clicked cell.

## Retrieved Lessons
- **state-prediction-p06-h09**: g3 flips the clicked cell regardless of its value (0 or 1) and has no neighbor effects.  
- **state-prediction-p06-h15**: g3 flips the cell without affecting neighbors.  
- **glyph-driven-state-transition-management**: apply glyph-specific rules independently of neighbors.

## Execution Checklist
1. **Confirm the clicked cell is g3** (button F in this case).  
2. **Check the clicked cell's original value** (1 in this case).  
3. **Flip the clicked cell** (1 → 0).  
4. **Verify no neighbors are affected** (no changes to adjacent cells).  
5. **Generate the new board state** using the original state and the updated clicked cell.  

## Cautions
- The neighbor_table for g3 indicates no neighbor effects.  
- Ensure the clicked cell is within bounds and not at a boundary where neighbors would be clipped.  
- The terminal reward is 1 only if the final board matches the goal state.  
- No chained clicks or delayed updates are applied.  

Current observations and environment feedback always override this skill.