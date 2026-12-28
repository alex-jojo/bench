---
name: state-prediction-p06-h06
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- **If the clicked cell is 0:**  
  - Flip the clicked cell to 1.  
  - **No neighbors are affected.**  
- **If the clicked cell is 1:**  
  - Flip the clicked cell to 0.  
  - **Flip the neighbor to the right (if it exists).**  

**Supporting Evidence:**  
- Clicking **I (g1, 0)** in the initial state (001000110) flips I to 1 (001000111).  
- Clicking **G (g1, 1)** in state 001101111 flips G to 0 and H (right neighbor) to 0 (001101001).  

#### **Glyph g3**  
**Rule:**  
- **Regardless of the clicked cell's value (0 or 1):**  
  - Flip the clicked cell.  
  - **No neighbors are affected.**  

**Supporting Evidence:**  
- Clicking **F (g3, 0)** flips F to 1 (001001111).  
- Clicking **D (g3, 0)** flips D to 1 (001101111).  

#### **Glyph g2**  
**Rule:**  
- **No evidence from the trajectory to determine the rule.**  
- The only change to a g2 cell (H) occurred due to a g1 click, not a g2 click.  

---

### **Application Procedure**  
1. **Identify the glyph of the clicked cell.**  
2. **Check the original value of the clicked cell (0 or 1).**  
   - For **g1**:  
     - If 0 → flip the cell.  
     - If 1 → flip the cell and flip the right neighbor.  
   - For **g3**:  
     - Flip the cell regardless of its value.  
   - For **g2**:  
     - **No rule can be inferred from the given trajectory.**  

3. **Apply changes simultaneously using the original board state.**  
4. **Clip at boundaries and ignore out-of-bounds neighbors.**  

---

### **Unresolved Cases**  
- **g2 Rule:** No data from the trajectory to infer its behavior.  
- **g1 Rule for 1:** Only confirmed for the right neighbor (H) in the fourth step.  
- **g3 Rule:** No evidence of neighbor effects.  

This skill is grounded in the observed trajectory and applies to the given instance. Unresolved cases require further experimentation or additional data.
