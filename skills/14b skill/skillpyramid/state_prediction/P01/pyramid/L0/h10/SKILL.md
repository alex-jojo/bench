---
name: state-prediction-p01-h10
description: |
  Skill for Instance P01
---

### Skill for Instance P01

#### Glyph g1
**Rule:**  
When a **g1** cell is clicked and its original value is **0**, it flips to **1**. No neighboring cells are affected.  
**Evidence:**  
- In trajectory H10, clicking **I** (g1, value 0) flipped it to 1 (from `110101000` → `110101001`).  
- Clicking **H** (g1, value 0) flipped it to 1 (from `000001001` → `000001011`).  
**Unresolved:**  
- No observations of clicking a **g1** cell with original value **1** (e.g., if it were 1 and clicked, would it flip to 0?).

**Application:**  
Check the clicked cell's original value. If **0**, flip it to **1**. Ignore neighbors.

---

#### Glyph g3
**Rule:**  
When a **g3** cell is clicked and its original value is **1**, it flips to **0**, and its **left neighbor** (if it exists) also flips.  
**Evidence:**  
- Clicking **B** (g3, value 1) flipped **B** and **A** (from `110001001` → `000001001`).  
- Clicking **D** (g3, value 1) flipped **D** only (from `110101001` → `110001001`).  
**Unresolved:**  
- No observations of clicking a **g3** cell with original value **0** (e.g., would it flip itself and the right neighbor?).

**Application:**  
Check the clicked cell's original value. If **1**, flip it to **0** and flip the **left neighbor** (if within bounds).

---

#### Glyph g2
**Rule:**  
When a **g2** cell is clicked and its original value is **1**, it flips to **0**. No neighboring cells are affected.  
**Evidence:**  
- Clicking **F** (g2, value 1) flipped it to **0** (from `000001011` → `000000011`).  
**Unresolved:**  
- No observations of clicking a **g2** cell with original value **0** (e.g., would it flip itself?).

**Application:**  
Check the clicked cell's original value. If **1**, flip it to **0**. Ignore neighbors.

---

### Summary
- **g1** and **g2** rules are supported by single-flip observations when the clicked cell was **0** or **1**, respectively.  
- **g3** exhibits position-dependent neighbor effects when clicked with value **1** (left neighbor).  
- All rules are conditional on the **original value** of the clicked cell.  
- **Unresolved cases** involve clicking **g1**, **g2**, or **g3** cells with unobserved original values (e.g., **1** for g1, **0** for g3/g2).  

Use this skill to predict board transitions for new clicks, applying the above rules while acknowledging uncertainty in untested scenarios.
