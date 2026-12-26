---
name: state-prediction-p01-h20
description: |
  Skill for Instance P01
---

### Skill for Instance P01

#### Glyph g1
**Supporting Evidence:**
- Clicking **H** (g1, value 0) flipped H to 1 (Trajectory H20, step 2).
- Clicking **I** (g1, value 0) flipped I to 1 (Trajectory H20, step 3).
- Clicking **B** (g1, value 0) flipped B to 1 (Trajectory H20, step 4).

**Rule:**
When a **g1** cell is clicked **and its original value is 0**, it flips the **clicked cell only**. The effect does not involve neighbors. No evidence of neighbor changes exists in this trajectory, so the rule for **g1** when the clicked cell is **1** remains **untested**.

**Application:**
If a **g1** cell is clicked and its original value is **0**, flip the cell. If the original value is **1**, the rule is **unknown** based on this data.

---

#### Glyph g2
**Supporting Evidence:**
- Clicking **E** (g2, value 0) flipped E to 1 (Trajectory H20, step 1).

**Rule:**
When a **g2** cell is clicked **and its original value is 0**, it flips the **clicked cell only**. No neighbor changes were observed in this trajectory. The rule for **g2** when the clicked cell is **1** is **untested**.

**Application:**
If a **g2** cell is clicked and its original value is **0**, flip the cell. If the original value is **1**, the effect is **unknown**.

---

#### Glyph g3
**Supporting Evidence:**
- Clicking **B** (g3, value 0) flipped B to 1 (Trajectory H20, step 4).

**Rule:**
When a **g3** cell is clicked **and its original value is 0**, it flips the **clicked cell only**. No neighbor changes were observed in this trajectory. The rule for **g3** when the clicked cell is **1** is **untested**.

**Application:**
If a **g3** cell is clicked and its original value is **0**, flip the cell. If the original value is **1**, the effect is **unknown**.

---

### Summary
All observed transitions involve flipping the **clicked cell only** when the original value is **0**. The rules for **g1**, **g2**, and **g3** are **identical** in this context: **flip the clicked cell when it is 0**. However, the behavior when the clicked cell is **1** is **not determined** by this trajectory. Future observations with **clicked cells of value 1** are needed to complete the rules.
