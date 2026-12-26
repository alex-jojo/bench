

# Skill: Transition Rules for Glyphs in 3x3 Grid

## Glyph g1
**Rule**: Clicking a cell with glyph `g1` toggles the cell itself.  
**Evidence**:  
- **H03**: Clicking B (g1, value 0) toggles it to 1.  
- **H07**: Clicking H (g1, value 1) toggles it to 0.  
- **H19**: Clicking E (g1, value 0) toggles it to 1.  
**Application**: Always toggle the clicked cell regardless of its value.  

## Glyph g2
**Rule**:  
- If the cell is **1**, toggle the cell and its adjacent cells.  
- If the cell is **0**, toggle the cell itself.  
**Evidence**:  
- **H06**: Clicking F (g2, value 1) toggles F and adjacent cell C.  
- **H16**: Clicking C (g2, value 0) toggles it to 1.  
- **H12**: Clicking A (g2, value 0) toggles it to 1.  
**Application**:  
- Check the cell’s value before clicking.  
- For value 1: Toggle the cell and adjacent cells (up to 3 neighbors, respecting boundaries).  
- For value 0: Toggle only the cell.  

## Glyph g3
**Rule**: Clicking a cell with glyph `g3` toggles the cell itself.  
**Evidence**:  
- **H01**: Clicking E (g3, value 1) toggles it to 0.  
- **H05**: Clicking G (g3, value 1) toggles it to 0.  
- **H13**: Clicking D (g3, value 0) toggles it to 1.  
**Application**: Always toggle the clicked cell regardless of its value.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Check Value**: Observe the current value (0 or 1) of the clicked cell.  
3. **Apply Rule**:  
   - **g1**: Toggle the cell.  
   - **g2**:  
     - If value is 1: Toggle the cell and adjacent cells (up to 3 neighbors).  
     - If value is 0: Toggle only the cell.  
   - **g3**: Toggle the cell.  
4. **Simultaneous Updates**: Apply all changes based on the original board state before the click.  

**Unresolved Cases**:  
- No clear evidence of g2 toggling adjacent cells when the cell is 0.  
- No observed cases where g3 toggles adjacent cells.  

This skill applies to all boards and goals within the instance, using the inferred rules.