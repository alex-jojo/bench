# Button Click Transition Rules for g2 Glyph

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply glyph-specific transition rules for g2 glyph clicks on a 3x3 grid, toggling the clicked cell and modifying neighbors based on original states.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its glyph (g2).  
2. Check the clicked cell's original value (1).  
3. Toggle the clicked cell's value (0 → 1 or 1 → 0) using base-cell-flip.  
4. Apply g2-specific neighbor rules: if the clicked cell is 1, flip the right neighbor (G) only if it is 0.  
5. Update the board state using original values, respecting boundaries and keeping every other cell unchanged.  

## Retrieved Lessons
- **base-cell-flip**: Toggles the clicked cell's value (0 ↔ 1) without modifying neighbors.  
- **state-prediction-p07-h05**: Handles g2-specific neighbor effects (right neighbor flip when cell is 1).  
- **state-prediction-p07-h13**: Applies glyph-based rules uniformly across the board.  

## Execution Checklist
1. **Identify the clicked cell**: Confirm button F (row 2, column 3) has glyph g2.  
2. **Check original value**: The clicked cell (F) is 1.  
3. **Toggle clicked cell**: Apply base-cell-flip to change F from 1 → 0.  
4. **Apply g2 neighbor rules**:  
   - The clicked cell is 1.  
   - Check the right neighbor (G). Original value of G is 1.  
   - Since G is 1, no flip occurs.  
5. **Update board state**:  
   - Final board: A=0, B=1, C=0, D=1, E=1, F=0, G=1, H=1, I=1 → "010110111".  

## Cautions
- **Boundary checks**: Clip at board edges but do not modify out-of-bounds neighbors.  
- **Neighbor rules**: Only apply g2-specific effects (right neighbor flip) when the clicked cell is 1.  
- **Every other cell**: Ensure non-clicked cells remain unchanged unless explicitly modified by rules.  
- **Original values**: Use the board state before the click for all calculations.  

Current observations and environment feedback always override this skill.