---
name: state-prediction-p06-h11
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### **Glyph g1**
**Rule:**  
- When a **g1** cell is clicked:  
  - If the cell is **0**, flip **itself**, the **cell to the right**, and the **cell below** (if within bounds).  
  - If the cell is **1**, flip **itself** and the **cell to the right** (if within bounds).  

**Supporting Evidence:**  
- **Step 4 (click E, g1, 0):** E (0) → 1, F (0) → 1, H (1) → 0. Matches flipping self, right (F), and below (H).  
- **Step 7 (click G, g1, 1):** G (1) → 0, H (0) → 1. Matches flipping self and right (H).  

**Unresolved Cases:**  
- If a **g1** cell is clicked when it is **0** and the **cell below** is out of bounds (e.g., row 3, column x), the rule would only flip **self** and the **cell to the right**. This scenario is untested in the trajectory.

---

#### **Glyph g2**
**Rule:**  
- When a **g2** cell is clicked:  
  - If the cell is **0**, flip **itself** and the **cell two positions to the left** (if within bounds).  
  - If the cell is **1**, flip **itself** and the **cell to the right** (if within bounds).  

**Supporting Evidence:**  
- **Step 2 (click C, g2, 0):** C (0) → 1, A (1) → 0. Matches flipping self (C) and two left (A).  
- **Step 3 (click A, g2, 1):** A (1) → 0, B (1) → 0. Matches flipping self (A) and right (B).  

**Unresolved Cases:**  
- If a **g2** cell is clicked when it is **0** and the **cell two positions to the left** is out of bounds (e.g., column 1 or 2), only **self** would flip. This scenario is untested in the trajectory.

---

#### **Glyph g3**
**Rule:**  
- When a **g3** cell is clicked, **always flip itself**, regardless of its state (0 or 1).  

**Supporting Evidence:**  
- **Step 1 (click B, g3, 0):** B (0) → 1.  
- **Step 5 (click F, g3, 1):** F (1) → 0.  
- **Step 6 (click D, g3, 0):** D (0) → 1.  

**Unresolved Cases:**  
- No untested possibilities. The rule is consistent across all observed g3 clicks.

---

### **Application Procedure**  
To predict the board after a click:  
1. Identify the clicked cell’s **glyph** and its **current state (0 or 1)**.  
2. Apply the corresponding rule for that glyph:  
   - For **g1**, flip self, right, and below (if 0) or self and right (if 1).  
   - For **g2**, flip self and two left (if 0) or self and right (if 1).  
   - For **g3**, flip self.  
3. Clamp changes at board boundaries (no out-of-bounds flips).  
4. Apply all changes **simultaneously** using the **original board state**.  

**Note:** This skill is provisional and applies to the observed behavior in this instance. Unresolved edge cases (e.g., g1/g2 flips at board boundaries) require further testing.
