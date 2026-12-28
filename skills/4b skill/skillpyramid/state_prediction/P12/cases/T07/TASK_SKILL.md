# Predict Glyph Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph (g2) on a 3x3 grid, applying glyph-specific transition rules and neighbor updates.

## Possible Strategies
1. Identify the clicked cell (D) and its glyph (g2).  
2. Verify the clicked cell's value (0).  
3. Apply g2 transition rules: flip the clicked cell and its up neighbor.  
4. Update neighbors using the original board state.  
5. Generate the new board state after applying all rules simultaneously.  

## Retrieved Lessons
- **cell-flip-base**: Core flip operation for the clicked cell (0 → 1).  
- **state-prediction-p12-h20**: Glyph-specific rules for g2: flip up neighbor when cell is 0.  
- **neighbor_table_00_01_10_11**: Apply rules for (clicked=0, neighbor=0) → 1.  

## Execution Checklist
1. **Identify clicked cell**: D (row 2, column 1) with glyph g2 and value 0.  
2. **Flip clicked cell**: D changes from 0 → 1.  
3. **Update up neighbor (A)**: A (0) → 1.  
4. **Ignore other neighbors**: Right (E) and down (G) remain unchanged.  
5. **Apply simultaneous updates**: Use original board state (001001010) for all changes.  

## Cautions
- Ensure stencil definitions match the clicked cell's position (D is row 2, column 1).  
- Verify neighbor_table_00_01_10_11 entries for (clicked=0, neighbor=0) when applying g2 rules.  
- Boundary conditions (e.g., no left neighbor) are ignored.  

Current observations and environment feedback always override this skill.