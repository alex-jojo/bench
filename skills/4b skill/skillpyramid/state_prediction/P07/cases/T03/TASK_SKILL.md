# Button Click Transition Rules for Glyph g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply glyph-specific transition rules for g3 when clicking a cell with value 0, ensuring correct neighbor interactions and board state updates.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (0).  
2. Apply base-cell-flip to toggle the clicked cell's state (0 → 1).  
3. Verify that no neighbors are affected since the clicked cell is 0.  

## Retrieved Lessons
- **base-cell-flip**: Flips the clicked cell's state (0 ↔ 1) without modifying neighbors.  
- **state-prediction-p07-h13**: Confirms no neighbor interactions for g3 when the cell is 0.  

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2) has glyph g3 and value 0.  
2. **Apply base-cell-flip**: Toggle the clicked cell's value from 0 → 1.  
3. **Check neighbors**: No neighbors are affected because the clicked cell is 0.  
4. **Update the board**: Use original values (before click) to calculate changes.  

## Cautions
- Ensure stencil boundaries are respected and neighbor_table is applied only to original values.  
- If the clicked cell were 1, left and right neighbors would flip based on their original states.  
- Always verify that the clicked cell's value is flipped (0 ↔ 1) and no unintended neighbor changes occur.  

Current observations and environment feedback always override this skill.