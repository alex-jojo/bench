# Button Click Transition Rules for Glyph g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply glyph-specific transition rules for clicking a g3 cell with value 1, updating the board state according to neighbor interactions.

## Possible Strategies
1. Identify the clicked cell (E) and confirm its glyph (g3) and value (1).  
2. Apply base-cell-flip to toggle the clicked cell from 1 → 0.  
3. Update neighbors based on g3's rules:  
   - Left neighbor (D) flips if original value is 0 → 0 → 1.  
   - Right neighbor (F) flips if original value is 1 → 1 → 0.  
4. Verify changes using the original board state (before click).

## Retrieved Lessons
- **base-cell-flip**: Toggles clicked cell (1 → 0).  
- **state-prediction-p07-h17**: Specifies g3's neighbor effects: left/right flips based on original values.  
- **state-prediction-p07-h20**: Confirms g3's rules for neighbor interactions when clicked value is 1.

## Execution Checklist
1. **Identify clicked cell**: E (row 2, column 2) has glyph g3 and value 1.  
2. **Apply base-cell-flip**: E flips from 1 → 0.  
3. **Update neighbors**:  
   - Left neighbor D (original 0) → 1.  
   - Right neighbor F (original 1) → 0.  
4. **Final board state**: 110100100.  

## Cautions
- Assumes neighbor_table rules for g3: left and right neighbors flip based on original values.  
- No neighbor interactions for g1/g2.  
- Boundary checks: Clip at edges, but neighbors are unaffected.  
- Environment feedback always overrides this skill.