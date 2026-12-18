# Predict Board State for g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g1 glyph cell with a known pre-click value of 1, applying glyph-specific transition rules using the original board state.

## Possible Strategies
1. Confirm the clicked cell's glyph (g1) and pre-click value (1)
2. Apply g1 transition rules using the original board state
3. Calculate the new state with neighbor updates based on the clicked cell's value

## Retrieved Lessons
- **state-prediction-p07-basic-flip**: Toggles clicked g1/g2 cell value without modifying neighbors
- **state-prediction-p07-h19**: For g1, if clicked cell is 1, flip diagonally down-left neighbor (if within bounds)
- **state-prediction-p07-h12**: For g1, flip cell and diagonally up-right neighbor (if within bounds)

## Execution Checklist
1. **Identify Glyph**: Confirm clicked button G has glyph g1
2. **Check Value**: Verify pre-click value of G is 1
3. **Apply Rule**:
   - For g1 with value 1: 
     - Flip cell G (row 3, column 1) itself
     - Check diagonally up-right neighbor (button E, row 2, column 2)
4. **Boundary Handling**: 
   - If neighbor is out of bounds, only flip the clicked cell
5. **Simultaneous Updates**: 
   - Apply changes using the original board state "010101100"
6. **Final State**: 
   - Toggle G from 1 → 0
   - Toggle E from 0 → 1 (if within bounds)

## Cautions
- Assumes boundary clipping for out-of-bounds neighbors
- Requires explicit glyph confirmation before applying rules
- No chained clicks or delayed effects
- Must verify glyph and value before applying transition rules

Current observations and environment feedback always override this skill.