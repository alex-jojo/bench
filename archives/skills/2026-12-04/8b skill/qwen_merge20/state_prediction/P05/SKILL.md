

# Synthesized Skill for Instance P05: Glyph Transition Rules

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's state** (0 or 1) **before** the click.  
3. **Apply the glyph-specific rule** to determine which cells change:  
   - **g1**:  
     - If **1**, toggle **itself** and the cell **directly below** (if within bounds).  
     - If **0**, toggle **only itself**.  
   - **g2**:  
     - Toggle **only the clicked cell** regardless of state.  
   - **g3**:  
     - If **1**, toggle **itself** and the cell **directly to the right** (if within bounds).  
     - If **0**, toggle **only itself**.  
4. **Update all affected cells simultaneously** using the **original board state**.  
5. **Clip changes at board boundaries** (e.g., no cell below a bottom-row g1 cell).  

---

## Conditional Rules

### **Glyph g1**
- **Rule**:  
  - **State 1**: Toggle **itself** and the cell **directly below** (if within bounds).  
  - **State 0**: Toggle **only itself**.  
- **Evidence**:  
  - Clicking **B (g1, 1)** toggled **B** and **E** (directly below).  
  - Clicking **H (g1, 1)** toggled **H** (no cell below).  
  - Clicking **F (g1, 0)** toggled **F** (no evidence of toggling below).  
- **Unresolved**:  
  - No explicit evidence for **g1 state 0** toggling below.  
  - Boundary handling for edge cells (e.g., **H**) is assumed to clip changes.  

### **Glyph g2**
- **Rule**:  
  - **Always toggle itself** regardless of state (0 or 1).  
- **Evidence**:  
  - Clicking **G (g2, 1)** toggled **G**.  
  - Clicking **A (g2, 0)** toggled **A**.  
- **Unresolved**:  
  - No edge cases tested for **g2** (e.g., adjacent cell interactions).  

### **Glyph g3**
- **Rule**:  
  - **State 1**: Toggle **itself** and the cell **directly to the right** (if within bounds).  
  - **State 0**: Toggle **only itself**.  
- **Evidence**:  
  - Clicking **E (g3, 1)** toggled **E** and **F** (right).  
  - Clicking **I (g3, 0)** toggled **I** (no evidence of toggling right).  
- **Unresolved**:  
  - No explicit evidence for **g3 state 0** toggling right.  
  - Boundary handling for edge cells (e.g., **I**) is assumed to clip changes.  

---

## Unresolved Cases
1. **g1 State 0**: No observed transitions for **g1** when the cell is **0**. The rule for toggling below remains untested.  
2. **g3 State 0**: No observed transitions for **g3** when the cell is **0**. The rule for toggling right remains untested.  
3. **Boundary Interactions**:  
   - For **g1** in the bottom row (e.g., **H**), only the cell toggles.  
   - For **g3** in the rightmost column (e.g., **I**), only the cell toggles.  
4. **Chained Effects**:  
   - The rules assume no chained clicks; all changes are applied simultaneously using the original board state.  

---

## Example Predictions
### **Scenario 1**: Click **B (g1, 1)**  
- **Expected Result**:  
  - Toggle **B** and **E** (directly below).  
- **Note**: If **B** is in the bottom row, only **B** toggles.  

### **Scenario 2**: Click **E (g3, 1)**  
- **Expected Result**:  
  - Toggle **E** and **F** (directly to the right).  
- **Note**: If **E** is in the rightmost column, only **E** toggles.  

### **Scenario 3**: Click **G (g2, 0)**  
- **Expected Result**:  
  - Toggle **G**.  

---

## Notes
- **Boundary Handling**: Out-of-bounds cells are ignored.  
- **Simultaneous Updates**: All changes are applied based on the original board state before the click.  
- **Uncertainty**: Rules for **g1 state 0** and **g3 state 0** remain untested and require further observation.  

This skill synthesizes the most consistent rules from the provided sources, while explicitly noting unresolved cases and assumptions.