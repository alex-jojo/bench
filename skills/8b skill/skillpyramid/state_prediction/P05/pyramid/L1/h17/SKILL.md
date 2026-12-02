---
name: state-prediction-p05-h17
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, g3 with g2-toggle reuse
---

### Skill: Board Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** toggles the cell itself and the cell **directly below** it (if it exists).  
  - **Evidence**:  
    - Clicking **B** (g1, 0) toggled **B** and **E** (directly below).  
    - Clicking **F** (g1, 0) toggled **F** and **I** (directly below).  
    - Clicking **H** (g1, 1) toggled **H** (no cell below).  
    - Clicking **B** (g1, 1) toggled **B** and **E** (directly below).  
  - **Boundary Handling**: If the cell is on the bottom row (e.g., **H**), only the cell itself is toggled.  

#### **Glyph g2**
[reuse skill: state-prediction-p05-g2-toggle | when: clicking a g2 cell (A, C, G) | provides: toggles g2 cell state (0 ↔ 1)]
- **Rule**: Reused from state-prediction-p05-g2-toggle.  
  - **Boundary Handling**: No adjacent cells are toggled.  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** toggles the cell itself and the cell **directly to the right** (if it exists).  
  - **Evidence**:  
    - Clicking **D** (g3, 0) toggled **D** and **E** (directly to the right).  
  - **Boundary Handling**: If the cell is on the rightmost column (e.g., **I**), only the cell itself is toggled.  

---

### **Application Procedure**
1. **For g1**:  
   - Toggle the clicked cell and the cell directly below it (if within bounds).  
2. **For g2**:  
   - [reuse skill: state-prediction-p05-g2-toggle | when: clicking a g2 cell (A, C, G) | provides: toggle g2 cell state]  
3. **For g3**:  
   - Toggle the clicked cell and the cell directly to the right (if within bounds).  

### **Unresolved Cases**
- **g2 when the cell is 1**: No observed examples, so the rule remains untested.  
- **g3 when the cell is 1**: No observed examples, so the rule for 1 is unconfirmed.  

### **Example Prediction**
If a new board has a **g3** cell at position **D** (row 2, column 1) with value **0**, clicking it would toggle **D** and **E** (row 2, column 2).  

**Trajectory ID**: H17 (supports rules for g1, g2, and g3).  
**Uncertainty**: Rules for **g2** and **g3** when the cell is 1 are not fully validated.
