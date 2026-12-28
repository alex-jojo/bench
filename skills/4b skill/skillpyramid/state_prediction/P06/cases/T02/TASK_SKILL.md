# Glyph g1 Click State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g1 cell with value 1, applying neighbor transition rules based on the original board state.

## Possible Strategies
1. Identify the clicked cell (E) and its value (1).  
2. Apply glyph g1 transition rules: flip the clicked cell and update right/down neighbors based on their original values.  
3. Compute the new board state using the original values before the click.  

## Retrieved Lessons
- **glyph-driven-state-transition-management**: Apply glyph-specific rules to clicked cells.  
- **state-prediction-p06-h17**: g1 flips the cell and affects right/down neighbors based on original values.  
- **state-prediction-p06-h19**: g1 flips the cell and neighbors are updated based on original values.  

## Execution Checklist
1. **Identify the clicked cell**: E (row 2, column 2) with glyph g1 and value 1.  
2. **Flip the clicked cell**: E (1 → 0).  
3. **Update right and down neighbors**:  
   - Right neighbor F (original 0 → 1).  
   - Down neighbor H (original 1 → 0).  
4. **Clip at boundaries**: No out-of-bounds neighbors.  
5. **Apply changes simultaneously**: Use original board state for all updates.  

## Cautions
- Assumes the transition rules for g1 are applied as described.  
- Neighbor updates depend on original values before the click.  
- No chained clicks or delayed updates.  

Current observations and environment feedback always override this skill.