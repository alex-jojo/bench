# Predict Board State After G2 Click  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Apply glyph-specific transition rules to predict the board state after clicking a g2 cell with initial value 0, following the original state for simultaneous updates.  

## Possible Strategies  
1. Confirm the clicked cell (A) is g2 glyph with pre-click value 0  
2. Toggle the clicked cell's state from 0 to 1 using the base toggle operation  
3. Apply g2 transition rules for 0-value cell: toggle the cell to the right (B)  
4. Compute the new board state using the original values for all updates  

## Retrieved Lessons  
- **toggle-cell-state**: Invert clicked cell's state (0 ↔ 1) without neighbor changes  
- **state-prediction-p07-h08**: For g2 glyph, 0-value triggers right neighbor toggle, 1-value triggers bottom neighbor toggle  
- **state-prediction-p07-h19**: Ensure all changes apply simultaneously using the original board state  

## Execution Checklist  
- **Verify**: Clicked cell A is g2 glyph and pre-click value is 0  
- **Action**: Toggle cell A from 0 to 1 (independent change)  
- **Action**: Toggle cell B from 1 to 0 (right neighbor of g2 0-value cell)  
- **Confirm**: All other cells (C-I) remain unchanged  
- **Validate**: Final state uses original values for all calculations  

## Cautions  
- Do not apply chained clicks or sequential updates  
- Ensure neighbor toggles follow g2 rules: 0-value affects right cell, 1-value affects bottom cell  
- Clip at boundaries (no changes for edge cells if rules involve neighbors)  
- Always use the original board state for simultaneous updates  

Current observations and environment feedback always override this skill.