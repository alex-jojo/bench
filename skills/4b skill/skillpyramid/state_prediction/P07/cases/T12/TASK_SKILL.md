# Button Click Transition Rules for Glyph g1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the transition rules for clicking a cell with glyph g1, toggling its state and ensuring no neighbor changes.

## Possible Strategies
1. Identify the clicked cell (G) and its glyph (g1).  
2. Check the clicked cell's original value (1).  
3. Toggle the clicked cell's value (1 → 0).  
4. Confirm no neighbor changes due to g1's rule.  

## Retrieved Lessons
- **base-cell-flip**: Toggles the clicked cell's state (0 ↔ 1) without affecting neighbors.  
- **state-prediction-p07-h13**: Glyph g1 has no neighbor interactions.  
- **state-prediction-p07-h04**: Applies base-cell-flip for uniform toggling.  

## Execution Checklist
1. **Identify the clicked cell**: Button G (row 3, column 1) has glyph g1.  
2. **Check its original value**: The board before click is "010101100" → G is 1.  
3. **Toggle the clicked cell**: 1 → 0.  
4. **Verify no neighbor changes**: Glyph g1 has no neighbor effects.  

## Cautions
- Ensure neighbor stencil boundaries are respected.  
- Use original board values for all calculations.  
- No chained clicks or neighbor interactions for g1.  

Current observations and environment feedback always override this skill.