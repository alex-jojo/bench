---
name: state-prediction-p06-h01
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1**  
**Rule**: When the clicked cell is **1**, it flips (0→1 or 1→0), and its **up** and **right** neighbors flip.  
**Supporting Evidence**:  
- **Step 2**: Clicking **G** (g1, value 1) caused **G** (1→0), **D** (0→1), and **H** (1→0) to flip.  
- **Application**: For g1, clicking a 1 flips the cell and its up/down and right neighbors.  

---

#### **Glyph g2**  
**Rule**: When the clicked cell is **0 or 1**, it flips, and its **left** neighbor flips.  
**Supporting Evidence**:  
- **Step 1**: Clicking **C** (g2, value 1) caused **C** (1→0) and **B** (0→1) to flip.  
- **Step 4**: Clicking **C** (g2, value 0) caused **C** (0→1) and **B** (1→0) to flip.  
- **Step 6**: Clicking **A** (g2, value 1) caused **A** (1→0) to flip (no left neighbor).  
**Application**: For g2, clicking any value flips the cell and its left neighbor.  

---

#### **Glyph g3**  
**Rule**: When the clicked cell is **0**, it flips; when it is **1**, no change occurs.  
**Supporting Evidence**:  
- **Step 3**: Clicking **D** (g3, value 1) had no effect.  
- **Step 5**: Clicking **B** (g3, value 0) caused **B** (0→1) to flip.  
**Application**: For g3, clicking a 0 flips the cell; clicking a 1 has no effect.  

---

### **Unresolved Cases**  
- **g3** behavior for 1 is untested in other scenarios (e.g., clicking a g3 cell with value 1 in a different board configuration).  
- **g1** rules for edge cases (e.g., clicking a cell with no up or right neighbors) require further validation.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1/g2/g3).  
2. **Check the clicked cell's value** (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's value:  
   - **g1**: Flip the cell and its up/right neighbors if the cell is 1.  
   - **g2**: Flip the cell and its left neighbor regardless of the cell's value.  
   - **g3**: Flip the cell only if it is 0; no change if it is 1.  
4. **Simultaneously apply changes** using the original board state (before the click).  

This skill is derived from the observed trajectory and applies to all boards and goals.
