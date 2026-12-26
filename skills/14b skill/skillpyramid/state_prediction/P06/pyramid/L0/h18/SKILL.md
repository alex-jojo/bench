---
name: state-prediction-p06-h18
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### **Glyph g1**
- **Evidence**: 
  - Clicking a **g1** cell with value **0** (e.g., G in trajectory H18) flips the **clicked cell** and its **right neighbor** (e.g., G and H flipped from 0→1 and 0→1).
  - Clicking a **g1** cell with value **1** (e.g., I in trajectory H18) flips only the **clicked cell** (e.g., I flipped from 1→0).
- **Application**: 
  - When a **g1** cell is clicked, if its original value is **0**, flip itself and the **right neighbor**. If its original value is **1**, flip only itself.
- **Supporting Observations**: 
  - Trajectory H18: Step 1 (G: 0→1, H: 0→1), Step 4 (I: 1→0).

---

#### **Glyph g3**
- **Evidence**: 
  - Clicking **g3** cells (B and D in trajectory H18) had **no effect** on the board, regardless of their original value (0 or 1).
- **Application**: 
  - Clicking a **g3** cell has **no effect** on the board.
- **Supporting Observations**: 
  - Trajectory H18: Steps 3 (B: no change), 5 (D: no change).

---

#### **Glyph g2**
- **Evidence**: 
  - Clicking a **g2** cell with value **0** (e.g., H in trajectory H18) flips the **clicked cell**, its **up neighbor**, and **left neighbor** (e.g., H: 0→1, E: 1→0, G: 0→1).
  - Clicking a **g2** cell with value **0** (e.g., C in trajectory H18) had **no effect** on the board.
- **Uncertainty**: 
  - The rule for **g2** is **inconsistent**. One observed case (H) triggered flips, while another (C) did not. This may indicate a dependency on neighbor values or other unobserved conditions.
- **Application**: 
  - When a **g2** cell is clicked with value **0**, **flip the clicked cell, up neighbor, and left neighbor** (if applicable). However, this rule is **not fully confirmed** due to conflicting observations.
- **Supporting Observations**: 
  - Trajectory H18: Step 8 (H: 0→1, E: 1→0, G: 0→1), Step 6 (C: no change).

---

### Summary
- **g1**: Flips self and right neighbor (0→1) or self only (1→0).
- **g3**: No effect.
- **g2**: Uncertain rule (flip self, up, left on 0 in some cases, but not others). Requires further testing.
