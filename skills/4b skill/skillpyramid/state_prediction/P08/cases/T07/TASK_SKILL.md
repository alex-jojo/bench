# Predict Glyph g2 Click on Cell D

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph `g2` on cell `D` (row 2, column 1) with initial value `1`, applying transition rules for glyph `g2` and neighbor updates.

## Possible Strategies
1. **Identify the clicked cell** (D) and its glyph (g2).  
2. **Check the cell's original value** (1).  
3. **Apply glyph-specific transition rules** for `g2`: flip the clicked cell's value (1 → 0).  
4. **Update neighbors** using the stencil and neighbor_table, ensuring no changes to adjacent cells.  
5. **Construct the new board state** using the original board for simultaneous updates.  

## Retrieved Lessons
- **cell-flip-atomic**: Flips the clicked cell's value (0↔1) without modifying neighbors.  
- **state-prediction-p08-h17**: Clicking `g2` flips the cell's value and leaves neighbors unchanged.  
- **state-prediction-p08-h20**: Glyph `g2` transitions involve only the clicked cell, with no neighbor effects.  

## Execution Checklist
- **Confirm clicked cell**: D (row 2, column 1) with glyph `g2` and value `1`.  
- **Flip clicked cell**: Change D from `1` to `0`.  
- **Verify neighbors**: A, E, G remain unchanged (no stencil-based updates).  
- **Construct new board**: Use original state (011110111) to update D to `0`.  

## Cautions
- Ensure neighbor stencil is correctly applied (no changes to A, E, G).  
- Clip at boundaries (no cells below D or to the left of D).  
- Use original board state for simultaneous updates.  
- The terminal reward of `0` confirms rules apply independently of the goal.  

Current observations and environment feedback always override this skill.