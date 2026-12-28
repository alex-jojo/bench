# Predict Glyph g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph on a 3x3 grid, applying glyph-specific transition rules and neighbor effects.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its glyph (g1).  
2. Verify the clicked cell's original value (1).  
3. Apply g1 transition rules for the clicked cell and its neighbors.  
4. Calculate new values for all affected cells using original board state.  

## Retrieved Lessons
- **cell-flip-base**: Flips the clicked cell's state (0 ↔ 1).  
- **state-prediction-p12-h09**: Applies g1 rules: flip the cell and toggle right/down neighbors.  
- **state-prediction-p12-h08**: Defines neighbor updates based on (clicked, neighbor) pairs.  

## Execution Checklist
1. **Locate the clicked cell**: F (row 2, column 3) with glyph g1.  
2. **Verify original value**: F is 1.  
3. **Apply g1 rules**:  
   - Flip F from 1 → 0.  
   - Check right neighbor (none, as column 3 is boundary).  
   - Check down neighbor (I, row 3, column 3) with original value 0.  
     - Using neighbor_table_10 (clicked=1, neighbor=0 → 1).  
     - I becomes 1.  
4. **Simultaneously update**:  
   - F: 1 → 0.  
   - I: 0 → 1.  
   - Other cells remain unchanged.  

## Cautions
- Use original board values for neighbor calculations.  
- Clip at boundaries (no right neighbor for F).  
- Avoid chained clicks; apply all changes at once.  

Current observations and environment feedback always override this skill.