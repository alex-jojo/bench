---
name: state-prediction-p06-h02
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### Glyph g1
**Rule:**  
- **When clicked on 0:** Flip the clicked cell only.  
- **When clicked on 1:** Flip the clicked cell and its right neighbor (if within bounds).  

**Evidence:**  
- Clicking **G (g1, 1)** flipped G (1→0) and H (1→0).  
- Clicking **E (g1, 1)** flipped E (1→0) and F (1→0).  
- Clicking **I (g1, 0)** flipped I (0→1) only.  

**Application:**  
For any cell with glyph g1:  
1. If the cell is 0, toggle it alone.  
2. If the cell is 1, toggle it and its right neighbor (if exists).  

---

#### Glyph g2
**Rule:**  
- **When clicked on 0:** Flip the clicked cell and its left neighbor (if within bounds).  
- **When clicked on 1:** **Uncertain** (no observations in this trajectory).  

**Evidence:**  
- Clicking **C (g2, 0)** flipped C (0→1) and B (0→1).  
- Clicking **A (g2, 0)** flipped A (0→1) only (no left neighbor).  

**Application:**  
For any cell with glyph g2:  
1. If the cell is 0, toggle it and its left neighbor (if exists).  
2. If the cell is 1, the effect is **unconfirmed** (no data in this trajectory).  

---

#### Glyph g3
**Rule:**  
- **When clicked on 1:** Flip the clicked cell only.  
- **When clicked on 0:** **Uncertain** (no observations in this trajectory).  

**Evidence:**  
- Clicking **B (g3, 1)** flipped B (1→0) only.  
- Clicking **D (g3, 1)** flipped D (1→0) only.  

**Application:**  
For any cell with glyph g3:  
1. If the cell is 1, toggle it alone.  
2. If the cell is 0, the effect is **unconfirmed** (no data in this trajectory).  

---

### Summary of Uncertainties  
- **g2 (1):** No observations in this trajectory.  
- **g3 (0):** No observations in this trajectory.  

This skill is grounded in the provided trajectory (H02). Unobserved cases (e.g., g2 on 1, g3 on 0) remain unresolved.
