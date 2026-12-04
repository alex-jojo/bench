---
name: state-prediction-p06-h04
description: |
  Skill for Instance P06
---

### Skill for Instance P06

This skill infers the state-transition rules for glyphs **g1**, **g2**, and **g3** based on the trajectory **H04**. Observations are grounded in the recorded transitions, with uncertainty noted where evidence is insufficient.

---

#### **Glyph g1**  
**Rule**: When a **g1** cell is **0**, clicking it toggles **itself**, its **right neighbor**, and its **down neighbor**.  
**Supporting Evidence**:  
- In **step 3**, clicking **E** (g1, 0) flipped **E** (0→1), **F** (right, 0→1), and **H** (down, 1→0).  
- No evidence for **g1** when the cell is **1**.  

**Application**:  
- Check if the clicked cell is **0**. If so, toggle the cell, its right neighbor, and its down neighbor (if in bounds).  

---

#### **Glyph g2**  
**Rule**: When a **g2** cell is **0**, clicking it toggles **itself**, its **left neighbor**, and its **up neighbor**.  
**Supporting Evidence**:  
- In **step 2**, clicking **C** (g2, 0) flipped **C** (0→1) and **B** (left, 0→1).  
- In **step 5**, clicking **H** (g2, 0) flipped **H** (0→1), **G** (left, 1→0), and **E** (up, 1→0).  
- No evidence for **g2** when the cell is **1**.  

**Application**:  
- Check if the clicked cell is **0**. If so, toggle the cell, its left neighbor, and its up neighbor (if in bounds).  

---

#### **Glyph g3**  
**Rule**: Clicking a **g3** cell toggles **only itself**, regardless of its current state (0 or 1).  
**Supporting Evidence**:  
- In **step 1**, clicking **B** (g3, 1) toggled **B** (1→0).  
- In **step 4**, clicking **D** (g3, 0) toggled **D** (0→1).  
- No evidence for neighbor effects.  

**Application**:  
- Toggle the clicked cell (0→1 or 1→0). No neighbors are affected.  

---

### **Unresolved Cases**  
- **g1** and **g2** rules are only observed for cells in state **0**. Their behavior when the cell is **1** is unknown.  
- The rules are derived from **H04** and may not generalize to other boards or goals without further testing.  

**Cited Trajectory**: H04 (steps 1–5).  
**Uncertainty**: Rules for **g1** and **g2** when the cell is **1** are untested.
