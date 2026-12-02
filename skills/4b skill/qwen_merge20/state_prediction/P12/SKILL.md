

# State-Transition Rules for Glyphs g1, g2, and g3

## Application Procedure

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's current state** (0 or 1) before the click.  
3. **Apply the corresponding rule** for the glyph and the cell's value:  
   - **g1**:  
     - If the cell is **0**, toggle the cell and the cell **directly below** it (if within bounds).  
     - If the cell is **1**, toggle the cell and the cell **directly above** it (if within bounds).  
   - **g2**:  
     - If the cell is **0**, toggle the cell and the cell **directly above** it (if within bounds).  
     - If the cell is **1**, toggle the cell only.  
   - **g3**:  
     - If the cell is **0**, toggle the cell and the cell **directly to the left** (if within bounds).  
     - If the cell is **1**, toggle the cell and the cell **directly to the right** (if within bounds).  
4. **Apply changes simultaneously** using the original board state before the click.  
5. **Clip at boundaries**: If a neighbor is out of bounds, ignore it.  

---

## Conditional Rules

### **Glyph g1**
- **When clicked on a 0 cell**:  
  - Toggle the cell to 1.  
  - Toggle the cell directly below it (if within bounds).  
- **When clicked on a 1 cell**:  
  - Toggle the cell to 0.  
  - Toggle the cell directly above it (if within bounds).  
- **Boundary Rule**: If the cell is in the bottom row, the "below" cell is ignored. If the cell is in the top row, the "above" cell is ignored.  

### **Glyph g2**
- **When clicked on a 0 cell**:  
  - Toggle the cell to 1.  
  - Toggle the cell directly above it (if within bounds).  
- **When clicked on a 1 cell**:  
  - Toggle the cell to 0.  
  - No other cells are affected.  
- **Boundary Rule**: If the cell is in the top row, the "above" cell is ignored.  

### **Glyph g3**
- **When clicked on a 0 cell**:  
  - Toggle the cell to 1.  
  - Toggle the cell directly to the left (if within bounds).  
- **When clicked on a 1 cell**:  
  - Toggle the cell to 0.  
  - Toggle the cell directly to the right (if within bounds).  
- **Boundary Rule**: If the cell is in the leftmost column, the "left" cell is ignored. If the cell is in the rightmost column, the "right" cell is ignored.  

---

## Unresolved Cases

1. **Glyph g1**:  
   - In some sources (e.g., H01, H07, H10, H11, H15, H17), g1 toggles the cell and below when 0, and above when 1. However, H05 and H20 suggest that g1 only toggles the cell. This discrepancy requires further evidence to resolve.  
   - In H01, clicking F (g1, 0) toggles F but leaves E (below) unchanged, suggesting potential boundary effects or unobserved rules.  

2. **Glyph g2**:  
   - H06 and H19 suggest that g2 toggles the cell and left/right neighbors when 0, but this is not consistently observed in the trajectory. The rule for g2 when 0 is primarily supported by H07, H10, H11, H15, H17, and H20.  

3. **Glyph g3**:  
   - H07, H10, H11, H15, H17, and H19 suggest that g3 toggles the cell and left when 0, and right when 1. However, H05 and H20 claim that g3 only toggles the cell. This conflict remains unresolved.  

4. **Boundary Behavior**:  
   - The rules for g1, g2, and g3 at the edges of the board (e.g., corners) are not fully generalized. For example, clicking a g1 cell in the bottom row may only toggle the cell itself, and clicking a g3 cell in the leftmost column may only toggle the cell.  

---

## Terminal Reward Logic

- The terminal reward is **1** if the final board matches the goal (`100011110`) after all clicks.  
- The reward is **0** if the final board does not match the goal, regardless of intermediate steps.  

---

## Notes

- The rules are derived from the provided trajectory and sources, but some conflicts remain unresolved.  
- The application procedure assumes that all glyphs behave as described, with exceptions noted in the unresolved cases.  
- Boundary effects and edge cases are not fully generalized and may require additional observations.