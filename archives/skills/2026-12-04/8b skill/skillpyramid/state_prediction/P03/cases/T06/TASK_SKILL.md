# Skill: Predict Board State After Click  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a cell with glyph g1, g2, or g3, applying value-dependent transition rules while preserving the original board state for simultaneous updates.  

## Possible Strategies  
1. **Identify the clicked cell's glyph and value** from the board state.  
2. **Apply glyph-specific rules**:  
   - **g1**: If value is **1**, toggle the cell itself and the cell to the right (if exists); if value is **0**, toggle only the cell.  
   - **g2**: If value is **0**, toggle only the cell; if value is **1**, rule is unresolved.  
   - **g3**: Toggle only the cell regardless of value.  
3. **Simultaneously update** the board using the original state before the click.  

## Retrieved Lessons  
- **Base Operation**: Use `toggle-cell-value` to invert the clicked cell's value (0 ↔ 1).  
- **g1 Rules**: For value **1**, toggle the cell and right/below neighbors (if within bounds). For value **0**, toggle only the cell.  
- **Boundary Handling**: Edge cells only toggle valid neighbors (e.g., H in row 3 has no cell below).  
- **State Preservation**: All changes are based on the board state **before** the click.  

## Execution Checklist  
1. **Verify the clicked cell's glyph and value**:  
   - For H (row 3, column 2), glyph is **g1**, value is **1**.  
2. **Apply g1 rules for value 1**:  
   - Toggle the cell itself (H) and the cell to the right (I).  
   - No cell below H (row 3 is the last row).  
3. **Simultaneously update the board**:  
   - Original state: `110010110` (A=1, B=1, C=0, D=0, E=1, F=0, G=1, H=1, I=1).  
   - After toggling H and I: H=0, I=0.  
   - New state: `110010100` (A=1, B=1, C=0, D=0, E=1, F=0, G=1, H=0, I=0).  

## Cautions  
- **Unresolved Cases**: g2 with value **1** has no defined rules.  
- **Boundary Conditions**: Ensure neighbor checks respect grid limits (e.g., no cell below H).  
- **State Preservation**: Always use the original board state for calculations; do not apply changes incrementally.  

Current observations and environment feedback always override this skill.