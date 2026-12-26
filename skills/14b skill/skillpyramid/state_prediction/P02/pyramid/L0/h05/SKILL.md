---
name: state-prediction-p02-h05
description: |
  Skill for Instance P02
---

### Skill for Instance P02

#### **Glyph g1**
**Rule:**  
- **When clicked on 0:** Flip the clicked cell only.  
- **When clicked on 1:** Flip the clicked cell and the cell directly below it (down).  

**Supporting Evidence:**  
- **Trajectory H05, Step 2:** Clicked A (g1, value 0) → only A flipped (0→1).  
- **Trajectory H05, Step 5:** Clicked F (g1, value 1) → F (1→0) and I (1→0) flipped.  

**Application Procedure:**  
1. Identify the clicked cell's original value (0 or 1).  
2. If 0: Flip the clicked cell only.  
3. If 1: Flip the clicked cell and the cell directly below it (if within bounds).  

---

#### **Glyph g2**
**Rule:**  
- **Regardless of clicked cell's value (0 or 1):** Flip the clicked cell only.  

**Supporting Evidence:**  
- **Trajectory H05, Step 1:** Clicked D (g2, value 0) → only D flipped (0→1).  
- **Trajectory H05, Step 3:** Clicked E (g2, value 0) → only E flipped (0→1).  
- **Trajectory H05, Step 7:** Clicked C (g2, value 1) → only C flipped (1→0).  

**Application Procedure:**  
1. Flip the clicked cell only, regardless of its original value.  

---

#### **Glyph g3**
**Rule:**  
- **When clicked on 0:** Flip the clicked cell only.  
- **When clicked on 1:** **Unresolved.** No evidence in the provided trajectory to determine the effect.  

**Supporting Evidence:**  
- **Trajectory H05, Step 4:** Clicked I (g3, value 0) → only I flipped (0→1).  
- **Trajectory H05, Step 6:** Clicked I (g3, value 0) → only I flipped (0→1).  

**Application Procedure:**  
1. If the clicked cell is 0: Flip it only.  
2. If the clicked cell is 1: **Unknown behavior** (not observed in the provided trajectory).  

---

### Notes on Unresolved Cases  
- **g3 (1):** No recorded attempts clicked a g3 cell with value 1. The rule for this case cannot be determined from the given data.  
- **g1 (down direction):** The "down" neighbor is defined as the cell directly below (e.g., F → I). Boundary checks are applied (e.g., clicking I (row 3) has no "down" neighbor).  
- **g2:** Consistently flips only the clicked cell, regardless of its original value.
