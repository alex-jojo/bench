# Skill: Predict Board State After G2 Click  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a g2 cell with value 1, applying glyph-specific transition rules for neighbor interactions and simultaneous updates.  

## Possible Strategies  
1. **Verify the clicked cell**: Confirm it is g2 and has value 1 (button E).  
2. **Apply g2 rules**: Toggle the clicked cell and its right neighbor (if not on the right edge).  
3. **Simultaneous updates**: Apply changes using the original board state.  
4. **Generate output**: Output the new board state with toggled cells.  

## Retrieved Lessons  
- **Base toggle**: Use `toggle-cell-value` to flip the clicked cell's value (0 ↔ 1).  
- **Neighbor rules**: For g2, toggle the right neighbor if not on the right edge (column 3).  
- **Boundary checks**: Ensure no wrap-around; right edge cells (column 3) only toggle themselves.  
- **Simultaneous updates**: All changes are applied based on the original board state before the click.  

## Execution Checklist  
1. **Check glyph**: Confirm the clicked cell (E) has glyph g2.  
2. **Check value**: Verify the clicked cell (E) is 1 before the click.  
3. **Determine position**: Identify if the clicked cell (E, column 2) is on the right edge (column 3).  
4. **Toggle cell**: Flip the clicked cell (E) from 1 → 0.  
5. **Toggle neighbor**: Flip the right neighbor (F, column 3) from 0 → 1.  
6. **Preserve others**: Leave all other cells (A, B, C, D, G, H, I) unchanged.  
7. **Output state**: Generate the new board state as `111101100` (A=1, B=1, C=1, D=1, E=0, F=1, G=1, H=0, I=0).  

## Cautions  
- **Unresolved rules**: Neighbor toggling for g2 when the cell is 0 is not fully validated.  
- **Boundary cells**: Right edge cells (column 3) only toggle themselves.  
- **Simultaneous updates**: All changes depend on the original board state, not intermediate steps.  
- **Glyph dependency**: Rules vary by glyph (g1/g2/g3) and cell value (0/1).  

Current observations and environment feedback always override this skill.