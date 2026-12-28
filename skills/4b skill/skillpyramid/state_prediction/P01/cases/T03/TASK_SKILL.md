# Predict G2 Click Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell (button F) with specific neighbor modification rules.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its glyph (g2).  
2. Verify the clicked cell's original value (1).  
3. Apply flip to the clicked cell (0 → 1 or 1 → 0).  
4. Modify neighboring cells using glyph-specific neighbor_table rules.  

## Retrieved Lessons
- **flip-cell**: Flips the clicked cell and applies neighbor modifications based on the glyph and original state.  
- **state-prediction-p01-h03**: Applies state transitions for glyphs g1, g2, and g3 using neighbor_table rules.  

## Execution Checklist
1. **Locate the clicked cell**: Button F (row 2, column 3) has glyph g2.  
2. **Check original value**: Clicked cell (F) is 1.  
3. **Flip the clicked cell**: Change F from 1 → 0.  
4. **Modify neighbors**:  
   - **Down (I)**: Original value 1 → apply neighbor_table for (clicked=1, neighbor=1) → 0.  
   - **Right (out of bounds)**: Clip.  

## Cautions
- Ensure neighbor_table is applied correctly based on the glyph and original state.  
- Clip out-of-bound neighbors.  
- Verify that the final board state matches the expected transitions.  

Current observations and environment feedback always override this skill.