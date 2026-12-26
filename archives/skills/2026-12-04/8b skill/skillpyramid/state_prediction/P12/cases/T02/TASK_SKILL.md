# Glyph Transition Rules for g1, g2, and g3  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict board state changes after clicking a cell with glyph g1, applying state-dependent toggling and boundary clipping rules.  

## Possible Strategies  
1. Confirm the clicked cell's glyph (g1) and pre-click value (1) from the observation.  
2. Apply g1's rule for value 1: toggle itself and the cell to the right (if exists).  
3. Use the original board state (010001111) to calculate changes.  
4. Clip boundary interactions (e.g., no cell to the right of I).  
5. Simultaneously update affected cells (B and C in this case).  

## Retrieved Lessons  
- **state-prediction-p12-glyph-rules**: For g1 value 1, toggle self and right neighbor. Verify boundary clipping (e.g., no right neighbor for C).  

## Execution Checklist  
- **Check glyph**: Confirm clicked cell B has glyph g1.  
- **Verify value**: Ensure pre-click value is 1 (observed as "clicked cell value: 1").  
- **Determine neighbors**: For g1 value 1, target self (B) and right neighbor (C).  
- **Apply toggles**:  
  - B (1 → 0)  
  - C (0 → 1)  
- **Preserve others**: D, E, F, G, H, I remain unchanged.  
- **Validate boundaries**: No right neighbor for C? No—C has a right neighbor (D). Wait, original board: A B C D E F G H I. Clicking B (column 2), right neighbor is C (column 3). So toggling B and C.  

## Cautions  
- Use original board state (010001111) for all calculations.  
- Do not apply changes sequentially—toggles must occur simultaneously.  
- For g1 value 1, ensure right neighbor exists (C is valid here).  
- If neighbors exceed board boundaries (e.g., clicking I), clip interactions.  

Current observations and environment feedback always override this skill.