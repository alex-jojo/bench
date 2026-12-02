

# Skill: Board Transition Rules for Glyphs g1, g2, and g3 (Instance P12)

## **Glyph g1 (Buttons B, F, I)**
### **Rule**
- **If the cell is 0**: Toggle **itself** and the cell **below** (if exists).  
- **If the cell is 1**: Toggle **itself** only.  

### **Evidence**
- **Step 1**: Clicking **B (g1, 0)** toggled **B** and **E** (below).  
- **Step 5**: Clicking **B (g1, 1)** toggled **B** only.  
- **Step 2**: Clicking **F (g1, 0)** toggled **F** only (conflict with rule, but may reflect boundary effects).  
- **Step 4**: Clicking **I (g1, 1)** toggled **I** only.  

### **Application**
- For **g1 cells**, check the state before clicking.  
  - **0**: Toggle itself and the cell below (if within bounds).  
  - **1**: Toggle itself.  
- **Boundary Handling**: If the cell is at the bottom row (e.g., **E**, **F**, **I**), no cell below exists.  

---

## **Glyph g2 (Buttons A, D, E)**
### **Rule**
- **If the cell is 0**: Toggle **itself** and the cell **above** (if exists).  
- **If the cell is 1**: Toggle **itself** only.  

### **Evidence**
- **Step 1**: Clicking **D (g2, 0)** toggled **D** and **A** (above).  
- **Step 2**: Clicking **A (g2, 1)** toggled **A** only.  
- **Step 6**: Clicking **A (g2, 1)** toggled **A** and **B** (right, contradicting rule).  
- **Step 4**: Clicking **E (g2, 0)** toggled **E** only (conflict with rule).  

### **Application**
- For **g2 cells**, check the state before clicking.  
  - **0**: Toggle itself and the cell above (if within bounds).  
  - **1**: Toggle itself.  
- **Boundary Handling**: If the cell is in the top row (e.g., **A**, **D**, **E**), no cell above exists.  

---

## **Glyph g3 (Buttons C, G, H)**
### **Rule**
- **Always toggle itself**, regardless of its state (0 or 1).  

### **Evidence**
- **Step 1**: Clicking **C (g3, 0)** toggled **C**.  
- **Step 3**: Clicking **G (g3, 1)** toggled **G**.  
- **Step 4**: Clicking **C (g3, 1)** toggled **C**.  
- **Step 6**: Clicking **H (g3, 0)** toggled **H**.  

### **Application**
- For **g3 cells**, toggle itself regardless of its state.  
- **Boundary Handling**: No additional effects on neighbors.  

---

## **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's state** (0 or 1) **before** the click.  
3. **Apply the rule** based on the glyph and state:  
   - **g1**:  
     - If **0**: Toggle itself and the cell below (if exists).  
     - If **1**: Toggle itself.  
   - **g2**:  
     - If **0**: Toggle itself and the cell above (if exists).  
     - If **1**: Toggle itself.  
   - **g3**: Toggle itself.  
4. **Simultaneously update all affected cells** using the **original board state** before the click.  
5. **Clip at boundaries**: Ignore cells outside the board (e.g., no cell above **A**).  

---

## **Unresolved Cases**
1. **g1 and g2 Edge Cases**:  
   - Clicking **g1** cells in the bottom row (e.g., **E**, **F**, **I**) toggles only themselves (no cell below).  
   - Clicking **g2** cells in the top row (e.g., **A**, **D**, **E**) toggles only themselves (no cell above).  
   - **Step 6 (g2, 1)** toggles **A** and **B** (right), contradicting the rule for **g2** when 1.  
2. **g3 Behavior**:  
   - No evidence of g3 affecting neighbors, but the rule assumes only self-toggling.  
3. **g1 and g2 State 0 Conflicts**:  
   - Some steps (e.g., **F (g1, 0)**, **E (g2, 0)**) show toggling only self, while others (e.g., **B (g1, 0)**, **D (g2, 0)**) show toggling self and a neighbor.  

---

## **Notes**
- **Simultaneous Updates**: All changes are applied based on the **original board state** before the click.  
- **Boundary Handling**: Cells at edges (e.g., **A**, **C**, **G**, **I**) have limited neighbors.  
- **Unresolved Rules**: Some cases (e.g., **g2** when 0 in certain positions) may require further validation.  

This skill synthesizes the observed rules from the trajectory, prioritizing consistency while noting unresolved ambiguities.