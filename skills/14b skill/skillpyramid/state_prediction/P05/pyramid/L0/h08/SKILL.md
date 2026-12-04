---
name: state-prediction-p05-h08
description: |
  Skill for Instance P05
---

### Skill for Instance P05

#### **g1 Transition Rule**
**Observations**:  
- Clicking **H (g1)** when its value was **1** toggled it to **0** (step 3).  
- Clicking **H (g1)** when its value was **0** had **no effect** (step 3).  

**Rule**:  
- When a **g1** cell is clicked:  
  - If its value is **1**, toggle the cell itself.  
  - If its value is **0**, do nothing.  

**Application**:  
- For any **g1** cell, check its pre-click value. If **1**, flip it; otherwise, leave it unchanged.  

---

#### **g2 Transition Rule**  
**Observations**:  
- Clicking **A (g2)** when its value was **1** toggled it to **0** (step 2).  
- Clicking **G (g2)** when its value was **0** toggled it to **1** (step 5).  

**Rule**:  
- When a **g2** cell is clicked, **always toggle the cell itself**, regardless of its pre-click value.  

**Application**:  
- For any **g2** cell, flip its value (0→1 or 1→0) upon clicking.  

---

#### **g3 Transition Rule**  
**Observations**:  
- Clicking **E (g3)** when its value was **1** toggled **E** and its right neighbor **F** (step 1).  
- Clicking **I (g3)** when its value was **0** toggled **I** itself (step 4).  

**Rule**:  
- When a **g3** cell is clicked:  
  - If its value is **1**, toggle the cell and its **right neighbor** (if within bounds).  
  - If its value is **0**, toggle the cell itself.  

**Application**:  
- For **g3**, check the pre-click value:  
  - **1**: Flip the cell and its right neighbor (if column < 3).  
  - **0**: Flip the cell itself.  

---

### **Unresolved Cases**  
- **g3** behavior when clicked on a **1** in column 3 (no right neighbor) is untested. The rule assumes it would toggle only the cell itself in such a case, but this has not been verified.  
- **g1** behavior when clicked on a **1** in boundary positions (e.g., column 1) is not tested, but the rule applies to all cells.  

### **Evidence Summary**  
- **g1**: Confirmed by steps 3 (H:1→0, H:0→0).  
- **g2**: Confirmed by steps 2 (A:1→0) and 5 (G:0→1).  
- **g3**: Confirmed by steps 1 (E:1→0, F:1→0) and 4 (I:0→1).  

This skill is derived from trajectory **H08** and applies to any board with glyphs **g1**, **g2**, or **g3**.
