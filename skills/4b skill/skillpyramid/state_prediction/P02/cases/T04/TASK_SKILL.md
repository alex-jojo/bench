# State Prediction for g1 Click on Cell F

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g1 on cell F (row 2, column 3) with initial value 1.

## Possible Strategies
1. Confirm glyph and cell value for F (g1, value 1).  
2. Apply transition rules for g1 with value 1:  
   - Clicked cell (F) flips from 1 → 0.  
   - Neighbors (E, G) are updated based on their original values and the clicked value.  
3. Use neighbor_table_00_01_10_11 to determine final neighbor values.  

## Retrieved Lessons
- **state-prediction-p02-h12**: Glyph g1 transitions involve flipping the clicked cell and specific neighbors.  
- **state-prediction-p02-h15**: Neighbor updates use (clicked, neighbor) pairs to determine final values.  
- **state-prediction-p02-h03**: State transitions require simultaneous updates using original board values.  

## Execution Checklist
1. Verify cell F is glyph g1 and value 1.  
2. Apply flip to cell F (1 → 0).  
3. Identify valid neighbors: E (row 1, column 3), G (row 3, column 3).  
4. For each neighbor:  
   - Use original values (E=0, G=0).  
   - Apply neighbor_table for (clicked=1, neighbor=0) → 1.  
5. Update neighbors to 1.  
6. Combine all changes: F=0, E=1, G=1.  

## Cautions
- Only apply rules to valid neighbors (clip out-of-bound cells).  
- Use original board values for all calculations.  
- Ensure simultaneous updates do not chain clicks.  
- This skill assumes standard stencil rules for g1; adjust if environment feedback differs.  

Current observations and environment feedback always override this skill.