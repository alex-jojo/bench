---
name: state-prediction-p02-h02
description: |
  Skill Output
---

### Skill Output

#### **g1 Transition Rules**
- **Rule:** When a cell with glyph **g1** is clicked, it **flips** (0→1 or 1→0). **Neighbors are unaffected**.
- **Evidence:**  
  - Clicking **F** (g1, 0) in the initial state (000110111) resulted in **F→1** (000111111). No neighbors (C=0, E=1, I=1) changed.  
  - Clicking **A** (g1, 0) in the state 000111111 resulted in **A→1** (100111111). Neighbors (B=0, D=1) remained unchanged.  
- **Applicability:**  
  - **g1** cells flip independently of neighbors. No stencil effects.  
  - **Unverified:** If a **g1** cell is 1 and clicked, the rule remains consistent (1→0), but no examples are provided.  

---

#### **g2 Transition Rules**
- **Rule:** When a cell with glyph **g2** is clicked, it **flips** (0→1 or 1→0). **Neighbors are unaffected**.
- **Evidence:**  
  - Clicking **D** (g2, 1) in the state 100111001 resulted in **D→0** (100011001). Neighbors (A=1, E=1, G=0) remained unchanged.  
- **Applicability:**  
  - **g2** cells flip independently of neighbors. No stencil effects.  
  - **Unverified:** If a **g2** cell is 1 and clicked, the rule remains consistent (1→0), but no examples are provided.  

---

#### **g3 Transition Rules**
- **Rule:** When a cell with glyph **g3** is clicked, it **flips** (0→1 or 1→0). **Neighbors are updated** based on their original value:  
  - If the neighbor is **1**, it becomes **0**.  
  - If the neighbor is **0**, it remains **0** (no evidence for this case).  
- **Evidence:**  
  - Clicking **G** (g3, 1) in the state 100111001 resulted in **G→0** (100111001 → 100111001). Neighbor **H** (1) became **0**.  
  - No other examples for **g3** are provided.  
- **Applicability:**  
  - **g3** cells flip, and **neighbors are flipped only if they are 1**.  
  - **Unverified:** If a **g3** cell is 0 and clicked, or if a neighbor is 0, the behavior is not confirmed.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell’s original value** (0 or 1).  
3. **Flip the cell** to 1 if it was 0, or 0 if it was 1.  
4. **For g1 and g2:** No neighbors are affected.  
5. **For g3:**  
   - If the neighbor is **1**, it becomes **0**.  
   - If the neighbor is **0**, it remains **0** (no evidence for this case).  
6. **Apply all changes simultaneously** using the original board state.  

### **Unresolved Cases**
- **g3** behavior for neighbors with value **0** is not confirmed.  
- **g1 and g2** rules may have untested scenarios (e.g., clicking a **g1** cell with value 1).  
- The rules are based on the provided trajectory and may not cover all edge cases.
