---
name: state-prediction-p02-h06
description: |
  Skill for Instance P02
---

### Skill for Instance P02

#### Glyph g1
**Evidence:**
- Clicking **A (g1)** when it was **1** flipped it to **0** (step 4).
- Clicking **H (g1)** when it was **1** flipped it to **0** (step 5).

**Rule:**  
Clicking a **g1** cell toggles its value (0 ↔ 1), regardless of its original state. No neighbors are affected.  
**Application:** When a **g1** cell is clicked, flip its value (0→1 or 1→0). No changes to adjacent cells.

#### Glyph g2
**Evidence:**
- Clicking **C (g2)** when it was **1** flipped it to **0** (step 1).
- Clicking **C (g2)** when it was **0** flipped it to **1** (step 3).

**Rule:**  
Clicking a **g2** cell toggles its value (0 ↔ 1), regardless of its original state. No neighbors are affected.  
**Application:** When a **g2** cell is clicked, flip its value (0→1 or 1→0). No changes to adjacent cells.

#### Glyph g3
**Evidence:**
- Clicking **B (g3)** when it was **0** flipped it to **1** (step 2).
- Clicking **B (g3)** when it was **1** flipped it to **0** (step 7).
- Clicking **G (g3)** when it was **0** flipped it to **1** (step 6).
- Clicking **I (g3)** when it was **1** flipped it to **0** (step 8).

**Rule:**  
Clicking a **g3** cell toggles its value (0 ↔ 1), regardless of its original state. No neighbors are affected.  
**Application:** When a **g3** cell is clicked, flip its value (0→1 or 1→0). No changes to adjacent cells.

---

### Summary
- **All glyphs (g1, g2, g3)** follow the same rule: clicking a cell toggles its value (0 ↔ 1) **only** for the clicked cell.  
- **No neighbor effects** are observed in the provided trajectory.  
- **Unresolved:** The problem statement mentions neighbor interactions, but the evidence does not support them. Alternative rules (e.g., neighbor flips) cannot be ruled out without further data.  
- **Application:** For any click, flip the clicked cell’s value. Do not modify neighbors.
