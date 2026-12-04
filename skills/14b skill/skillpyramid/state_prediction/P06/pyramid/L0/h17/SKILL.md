---
name: state-prediction-p06-h17
description: |
  Skill for Instance P06
---

### Skill for Instance P06

This skill defines state-transition rules for glyphs **g1**, **g2**, and **g3** based on observed behavior in trajectory **H17**. Rules apply to the board state before a click, with changes applied simultaneously and clipped at board boundaries.

---

#### **Glyph g1**
- **Rule**:  
  - If the clicked cell is **0**, flip the **clicked cell**, its **right neighbor**, and its **down neighbor** (if in bounds).  
  - If the clicked cell is **1**, flip only the **clicked cell**.  
- **Evidence**:  
  - Clicking **E (g1)** (value 0) flipped E, F (right), and H (down).  
  - Clicking **I (g1)** (value 1) flipped only I.  
  - Clicking **G (g1)** (value 0) flipped G, H (right), and no down neighbor (out of bounds).  
- **Application**:  
  When clicking a g1 cell, check its value. If 0, flip the cell, right, and down neighbors. If 1, flip only the cell.

---

#### **Glyph g2**
- **Rule**:  
  - If the clicked cell is **0**, flip the **left neighbor** and the **up neighbor** (if in bounds).  
  - If the clicked cell is **1**, flip the **left neighbor** and the **clicked cell**.  
- **Evidence**:  
  - Clicking **H (g2)** (value 0) flipped G (left) and E (up).  
  - Clicking **C (g2)** (value 1) flipped B (left) and C (self).  
  - Clicking **H (g2)** (value 1) flipped G (left) and H (self).  
- **Application**:  
  When clicking a g2 cell, check its value. If 0, flip left and up. If 1, flip left and self.

---

#### **Glyph g3**
- **Rule**:  
  - If the clicked cell is **1**, flip only the **clicked cell**.  
  - If the clicked cell is **0**, the effect is **unobserved** (no recorded clicks on g3 with value 0).  
- **Evidence**:  
  - Clicking **D (g3)** (value 1) flipped only D.  
- **Application**:  
  When clicking a g3 cell, if it is 1, flip only the cell. The effect for value 0 is **unknown** due to lack of data.

---

### Unresolved Cases
- **g3 (value 0)**: No observed transitions for g3 when the clicked cell is 0. Alternative rules (e.g., flipping neighbors) cannot be confirmed.  
- **g1 (value 1)**: The rule (flip only self) is inferred from one example. Further observations are needed to confirm it applies universally.  

This skill is provisional and may require refinement with additional data.
