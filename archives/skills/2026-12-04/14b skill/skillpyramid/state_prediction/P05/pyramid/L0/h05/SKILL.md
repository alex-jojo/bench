---
name: state-prediction-p05-h05
description: |
  Skill for Instance P05
---

### Skill for Instance P05

#### Glyph g2 Transition Rule
**Observations:**
- Clicking a g2 cell toggles its value (0→1 or 1→0) **without affecting neighboring cells**.
- **Evidence from Trajectory H05:**
  - Step 1: Clicking **C (g2)** (value 0) changes it to **1** (no other cells change).
  - Step 4: Clicking **C (g2)** (value 1) changes it to **0** (no other cells change).
  - Step 5: Clicking **A (g2)** (value 0) changes it to **1** (no other cells change).
  - Step 6: Clicking **G (g2)** (value 1) changes it to **0** (no other cells change).

**Application:**  
When a g2 cell is clicked, its value is flipped (0↔1). No other cells are modified. This rule applies regardless of the cell's position or neighboring states.

---

#### Glyph g3 Transition Rule
**Observations:**
- Clicking a g3 cell **with value 1** toggles itself and the cell **immediately to the right** (if within bounds).
- **Evidence from Trajectory H05:**
  - Step 2: Clicking **D (g3)** (value 1) toggles **D→0** and **E→1**.
  - Step 3: Clicking **E (g3)** (value 1) toggles **E→0** and **F→0**.
  - **Boundary Behavior:** If the clicked g3 cell is in the rightmost column (e.g., F or I), only the cell itself is toggled (no right neighbor).

**Application:**  
When a g3 cell is clicked:
1. If the cell is **1**, toggle itself and the cell to the right (if it exists).
2. If the cell is **0**, no changes occur (untested possibility; no evidence of other behavior).

---

#### Glyph g1 Transition Rule
**Observations:**
- **No clicks on g1 cells (B, F, H) are recorded** in the provided trajectory.
- **No evidence** exists to determine g1's transition rules from this data.

**Application:**  
The rules for g1 are **undetermined** based on the current observations. Further testing on g1 cells is required to infer their behavior.

---

### Summary
- **g2:** Toggle the clicked cell's value (0↔1) only.
- **g3:** Toggle the clicked cell and the cell to the right (if in bounds), but only if the clicked cell is **1**.
- **g1:** Rules are **untested** in this trajectory.
