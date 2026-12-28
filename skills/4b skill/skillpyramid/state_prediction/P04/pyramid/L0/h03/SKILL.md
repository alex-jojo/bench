---
name: state-prediction-p04-h03
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph **g1** is clicked and its value is **0**, it **flips to 1** and **affects the right neighbor** (i.e., the cell to the right of the clicked cell).  
  - **Example**: Clicking **D** (g1, value 0) flips it to 1 and toggles **E** (right neighbor) from 0 to 1.  
  - **Boundary Behavior**: If the clicked cell is on the rightmost column, the right neighbor is **clipped** (no change).

#### **Glyph g2**
- **Rule**: When a cell with glyph **g2** is clicked, its value **flips** (0→1 or 1→0), and:  
  - **If the cell is 1**, it **flips to 0** and **affects the right neighbor**.  
  - **If the cell is 0**, it **flips to 1** and **affects the left neighbor**.  
  - **Example**:  
    - Clicking **B** (g2, value 1) flips it to 0 and toggles **C** (right neighbor) from 0 to 1.  
    - Clicking **F** (g2, value 0) flips it to 1 and toggles **E** (left neighbor) from 0 to 1.  
  - **Boundary Behavior**: If the clicked cell is on the leftmost column, the left neighbor is **clipped** (no change).

#### **Glyph g3**
- **Rule**: When a cell with glyph **g3** is clicked and its value is **1**, it **flips to 0** and **affects the left and right neighbors** (i.e., the cells to the left and right of the clicked cell).  
  - **Example**:  
    - Clicking **E** (g3, value 1) flips it to 0 and toggles **D** (left neighbor) and **F** (right neighbor).  
    - If the left or right neighbor is out of bounds, it is **clipped** (no change).  
  - **Boundary Behavior**: If the clicked cell is on the leftmost or rightmost column, the respective neighbor is **clipped**.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's value:  
   - **g1**: If value is 0 → flip to 1 and toggle right neighbor.  
   - **g2**: If value is 1 → flip to 0 and toggle right neighbor; if value is 0 → flip to 1 and toggle left neighbor.  
   - **g3**: If value is 1 → flip to 0 and toggle left and right neighbors.  
4. **Apply changes simultaneously** using the original board state (before the click).  
5. **Clip at boundaries** and **ignore out-of-bounds neighbors**.  

---

### **Supported Rules**
- **g1**: 0 → 1 (flip) + right neighbor toggle.  
- **g2**: 1 → 0 (flip) + right neighbor toggle; 0 → 1 (flip) + left neighbor toggle.  
- **g3**: 1 → 0 (flip) + left/right neighbor toggle.  

### **Unresolved Cases**
- The exact behavior of **g3** when the clicked cell is on the edge (e.g., **C** or **I**) is not fully confirmed by the trajectory. Further observations would be needed to refine the rule.  
- The interaction of **g2** with multiple neighbors (e.g., **H** in the third step) is not fully clarified.
