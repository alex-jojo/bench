

# Synthesized Skill for Instance P02: Glyph Transition Rules

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** (0 or 1) **before** the click.  
3. **Apply the glyph-specific rule** based on the value and glyph type:  
   - **g1**:  
     - If value is **1**, toggle **itself** and the **cell below** (if within bounds).  
     - If value is **0**, toggle **only itself**.  
   - **g2**:  
     - If value is **1**, toggle **itself**.  
     - If value is **0**, toggle **itself**.  
   - **g3**:  
     - If value is **1**, toggle **itself** and the **cell to the right** (if within bounds).  
     - If value is **0**, toggle **only itself**.  
4. **Simultaneously update** all affected cells using the **original board state** before the click.  
5. **Clip at boundaries** (e.g., no cell below row 3 or right of column 3).  

---

## Conditional Rules

### **Glyph g1**  
- **Rule**: Clicking a g1 cell toggles itself and the cell below if the value is 1; toggles itself only if the value is 0.  
- **Evidence**:  
  - Clicking **A (g1, 1)** toggled **A** and **D** (cell below).  
  - Clicking **F (g1, 0)** toggled only **F**.  
- **Unresolved**: Conflicting evidence in H05 and H06 suggests toggling only itself, but H01 and H03 provide evidence for toggling the cell below when value is 1.  

### **Glyph g2**  
- **Rule**: Clicking a g2 cell toggles itself regardless of its value.  
- **Evidence**:  
  - Clicking **D (g2, 1)** toggled only **D**.  
  - Clicking **C (g2, 0)** toggled only **C**.  
- **Unresolved**: No evidence of neighbor interactions, but H03 and H18 suggest possible toggling of adjacent cells when value is 1.  

### **Glyph g3**  
- **Rule**: Clicking a g3 cell toggles itself and the cell to the right if the value is 1; toggles itself only if the value is 0.  
- **Evidence**:  
  - Clicking **G (g3, 1)** toggled **G** and **H** (cell to the right).  
  - Clicking **B (g3, 0)** toggled only **B**.  
- **Unresolved**: H05 and H06 suggest toggling only itself, but H01 and H03 provide evidence for toggling the cell to the right when value is 1.  

---

## Unresolved Cases  
1. **g1 Rule Ambiguity**: Conflicting evidence between toggling only itself (H05, H06) and toggling the cell below when value is 1 (H01, H03).  
2. **g2 Neighbor Interactions**: No direct evidence for toggling adjacent cells, but H03 and H18 suggest possible interactions when value is 1.  
3. **g3 Rule Variability**: Conflicting evidence between toggling only itself (H05, H06) and toggling the cell to the right when value is 1 (H01, H03).  
4. **Boundary Behavior**: Rules for cells on edges (e.g., rightmost column for g1/g3) are untested.  

---

## Notes  
- **Simultaneous Updates**: All changes are applied based on the original board state before the click.  
- **Terminal Reward**: The recorded trajectory ends with a terminal reward of 1, confirming the goal state was achieved.  
- **Generalization**: Rules are inferred from the provided trajectory and may require adjustments for other boards or goals.  

This skill is based on the observed trajectory and applies to the given instance. Unresolved cases remain untested and may require further experimentation.