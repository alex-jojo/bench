# State Prediction for P07-H22  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking button H (glyph g2) when its value is 1, following glyph-specific rules.  

## Possible Strategies  
1. Confirm the clicked cell (H) has glyph g2 and value 1.  
2. Apply the rule for g2 when value is 1: toggle only the clicked cell (no neighbor effects).  
3. Use the original board state for simultaneous updates and boundary clipping.  

## Retrieved Lessons  
- **cell-self-toggle**: Core mechanism for flipping a cell's value (0↔1) without affecting neighbors.  
- **state-prediction-p07-h16**: Glyph-specific handling for g2: toggles only itself when value is 1.  
- **state-prediction-p07-h06**: Confirms g2 cells with value 1 trigger self-toggle only.  

## Execution Checklist  
1. **Verify the clicked cell**:  
   - Button H (position 8 in state_order) has glyph g2 and value 1.  
2. **Apply self-toggle**:  
   - Flip H’s value from 1 → 0 using [reuse skill: cell-self-toggle].  
3. **Boundary clipping**:  
   - No neighbor cells are affected (g2 with value 1 does not toggle right neighbor I).  
4. **Generate new board state**:  
   - Original state: `000100111` → Toggle H (position 8) → New state: `000100101`.  

## Cautions  
- Assumes no neighbor effects for g2 when value is 1 (confirmed by h16 and h06).  
- Does not account for untested scenarios (e.g., g1 rules or g3 with value 1).  
- Always use the original board state for simultaneous updates.  

Current observations and environment feedback always override this skill.