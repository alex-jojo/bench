# Glyph-Specific Toggle Prediction Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the post-click board state for a g2 glyph click on a 3x3 grid, applying state-dependent toggle rules to the clicked cell and its neighbors.  

## Possible Strategies  
1. Verify the clicked cell (F) has glyph g2 and pre-click value 0  
2. Apply g2 toggle rule for 0: toggle itself and left neighbor (E)  
3. Maintain other cells unchanged using original board state  
4. Validate boundary handling for column-edge cells  

## Retrieved Lessons  
- **state-prediction-p09-glyph-toggle**:  
  - g2 toggles itself and left neighbor when value is 0  
  - All changes are applied simultaneously using the original board state  
  - Boundary cells (e.g., column 1) have reduced adjacency  

## Execution Checklist  
- Confirm clicked cell F has glyph g2 and pre-click value 0  
- Identify left neighbor E (row 2, column 2)  
- Toggle cell F (0 → 1) and neighbor E (1 → 0) using original values  
- Keep all other cells (A, B, C, D, G, H, I) unchanged  
- Verify no cascading effects or chained clicks occur  

## Cautions  
- Ensure initial state verification matches the observed "011110100" pattern  
- Left neighbor E is valid (column 2) for cell F (column 3)  
- No additional neighbors are toggled for g2 when value is 0  
- Boundary handling ensures no out-of-range cells are affected  

Current observations and environment feedback always override this skill.