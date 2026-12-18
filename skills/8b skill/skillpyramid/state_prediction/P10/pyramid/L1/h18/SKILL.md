---
name: state-prediction-p10-h18
description: |
  Skill for Instance P10 with reused toggle operation
---

### Skill for Instance P10

#### **Glyph Transition Rules**
The rules for each glyph are inferred from the trajectory H18, which demonstrates consistent behavior across clicks. These rules apply universally to all boards and goals, with boundary conditions handled by clipping.

---

### **Glyph g1**
- **Rule**: Clicking a g1 cell **toggles** the clicked cell.
- **Evidence**:  
  - **Step 2**: Clicking **D** (g1) changes from `1` to `0`.  
  - **Step 5**: Clicking **B** (g1) changes from `1` to `0`.  
  - No neighboring cells are affected, confirming the rule applies only to the clicked cell.  
- **Application**: Clicking a g1 cell flips its state (0 ↔ 1). Neighbors remain unchanged.

---

### **Glyph g2**
- **Rule**: Clicking a g2 cell **toggles** the clicked cell **and** the neighbor to the **right** if it exists.  
- **Evidence**:  
  - **Step 1**: Clicking **E** (g2) toggles **E** (1 → 0) and **F** (0 → 1).  
  - **Step 4**: Clicking **F** (g2) toggles **F** (1 → 0) only (no right neighbor).  
- **Application**:  
  - If the clicked g2 cell has a right neighbor, both are toggled.  
  - If no right neighbor exists (e.g., **F**), only the clicked cell is toggled.  

---

### **Glyph g3**
- **Rule**: Clicking a g3 cell **toggles** the clicked cell **and** the neighbor to the **left** if it exists.  
- **Evidence**:  
  - **Step 3**: Clicking **C** (g3) toggles **C** (0 → 1) and **B** (0 → 1).  
- **Application**:  
  - If the clicked g3 cell has a left neighbor, both are toggled.  
  - If no left neighbor exists (e.g., **A**), only the clicked cell is toggled.  

---

### **Unresolved Cases**
- **Boundary Conditions**: The rules assume clipping at board edges. For example, clicking a corner cell (e.g., **A**, **C**, **G**, **I**) will not affect non-existent neighbors.  
- **Compound Stencils**: The trajectory does not include clicks on g2 or g3 cells with multiple neighbors (e.g., **E** or **G**), so rules for diagonal or compound neighbor interactions remain untested.  

---

### **Application Procedure**
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check for neighbors** (left/right) based on the cell's position:  
   - **g1**: [reuse skill: toggle-clicked-cell | when: g1 | provides: toggle clicked cell]  
   - **g2**: [reuse skill: toggle-clicked-cell | when: g2 | provides: toggle clicked cell] and toggle the right neighbor (if exists).  
   - **g3**: [reuse skill: toggle-clicked-cell | when: g3 | provides: toggle clicked cell] and toggle the left neighbor (if exists).  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries**; ignore non-existent neighbors.  

[reuse skill: toggle-clicked-cell | when: clicked cell is g1, g2, or g3 | provides: toggle clicked cell]
