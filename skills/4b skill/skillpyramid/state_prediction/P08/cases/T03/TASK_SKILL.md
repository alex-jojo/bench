# Predict Glyph g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell (A) with value 1, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell (A) and confirm its glyph (g3) and value (1).  
2. Apply the transition rule for glyph g3: flip the clicked cell's value (1 → 0).  
3. Update the board state using the original board configuration, ensuring no changes to neighbors.  

## Retrieved Lessons
- **cell-flip-atomic**: Flips the clicked cell's value (0↔1) without modifying neighbors.  
- **state-prediction-p08-h20**: Glyphs g1/g2/g3 all flip the clicked cell's value independently of neighbors.  
- **state-prediction-p08-h08**: No neighbor changes occur for any glyph, confirming the transition rule applies only to the clicked cell.  

## Execution Checklist
1. **Confirm the clicked cell** (A) has glyph `g3` and original value `1`.  
2. **Apply the flip operation**: Change A's value from `1` to `0`.  
3. **Verify neighbors** (B, D) remain unchanged per the original board state.  
4. **Construct the new board state** using the original values for all cells except the clicked cell.  

## Cautions
- Use the **original board state** for all calculations, not the updated one.  
- Ensure no neighbor-based rules are applied (e.g., stencils like `down_right`).  
- The terminal reward depends on matching the goal state, not the intermediate steps.  

Current observations and environment feedback always override this skill.