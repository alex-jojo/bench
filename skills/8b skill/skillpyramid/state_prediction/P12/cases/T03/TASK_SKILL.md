# Glyph Transition Prediction for g1 Click (P12)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a g1 cell with pre-click value 0, applying simultaneous toggles and boundary clipping rules.  

## Possible Strategies  
1. Confirm clicked cell (B) has glyph g1 and pre-click value 0  
2. Apply g1 transition rules for value 0: toggle itself and the cell below (E)  
3. Calculate new state using original board values (A=1, B=0, C=0, D=1, E=1, F=0, G=1, H=0, I=0)  
4. Clip boundary interactions (no cell below B in original board)  

## Retrieved Lessons  
- **state-prediction-p12-glyph-rules**: g1 value 0 toggles itself and the cell below. Boundary cells ignore non-existent neighbors. All changes must use original board state.  

## Execution Checklist  
- Verify clicked cell B has glyph g1 and pre-click value 0  
- Identify affected cells: B (itself) and E (cell below)  
- Toggle original values: B=0→1, E=1→0  
- Maintain other cells unchanged (A=1, C=0, D=1, F=0, G=1, H=0, I=0)  
- Confirm no diagonal or chained interactions  

## Cautions  
- Boundary cells (like B) have limited neighbors - only E exists below  
- Use original board state for all calculations  
- No intermediate rewards - focus on final state matching  

Current observations and environment feedback always override this skill.