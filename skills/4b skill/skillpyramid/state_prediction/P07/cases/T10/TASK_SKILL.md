# Button Click Transition Rules for Glyph g1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply glyph-specific click rules for g1 on a 3x3 grid, toggling the clicked cell's state and ensuring no neighbor modifications.

## Possible Strategies
1. Identify the clicked cell (I) and its glyph (g1).  
2. Check the clicked cell's original value (0).  
3. Toggle the clicked cell's value using base-cell-flip.  
4. Confirm no neighbor modifications per g1 rules.  

## Retrieved Lessons
- **base-cell-flip**: Toggles clicked cell (0 ↔ 1) with no neighbor changes.  
- **state-prediction-p07-h13**: Confirms g1 has no neighbor interactions.  
- **state-prediction-p07-h04**: Ensures uniform toggling for all glyphs.  

## Execution Checklist
1. **Identify the clicked cell**: Button I (row 3, column 3) has glyph g1.  
2. **Check original value**: Clicked cell value is 0.  
3. **Toggle clicked cell**: Flip 0 → 1.  
4. **Verify neighbors**: No neighbors are affected (g1 has no stencil).  
5. **Update board**: Apply changes using original state (no chained clicks).  

## Cautions
- Use original board values for neighbor calculations.  
- Clip at boundaries but leave neighbors unchanged.  
- Glyph g1 rules apply uniformly regardless of cell value.  

Current observations and environment feedback always override this skill.