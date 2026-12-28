# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph `g2` at position E (row 2, column 2), given the initial state "111110100" and the clicked cell's value of 1.

## Possible Strategies
1. **Identify the glyph** of the clicked cell (g2).  
2. **Check the cell's original value** (1).  
3. **Apply the transition rule** for `g2`: flip the clicked cell's value (1 → 0) and **no neighbors are affected**.  
4. **Update the board** using the original state before the click.  

## Retrieved Lessons
- **cell-flip-operation**: Flipping a `g2` cell toggles its value (0↔1) with no neighbor effects.  
- **state-prediction-p10-h08**: Confirms `g2` has no neighbor effects.  
- **state-prediction-p10-h09**: Reiterates that `g2` triggers only cell-flip without neighbor changes.  

## Execution Checklist
- **Verify the clicked cell** is E (row 2, column 2).  
- **Confirm the initial value** of E is 1.  
- **Apply the flip** to E (1 → 0).  
- **Ensure no neighbors** (D, F, H, I) are modified.  

## Cautions
- **No neighbor effects** for `g2` (per rules).  
- **Use original board state** for all calculations.  
- **Clip at boundaries** (not applicable here).  

Current observations and environment feedback always override this skill.