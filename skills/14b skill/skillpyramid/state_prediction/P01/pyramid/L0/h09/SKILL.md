---
name: state-prediction-p01-h09
description: |
  Skill for Instance P01
---

### Skill for Instance P01

#### Glyph g1
**Observed Behavior:**
- Clicking a **g1** cell with value **0** flips it to **1**, with **no effect on neighbors**.
- No evidence for the effect of clicking a **g1** cell with value **1** (no such clicks in the trajectory).

**Application:**
- When clicking a **g1** cell:
  - If the cell is **0**, flip it to **1**.
  - If the cell is **1**, **unknown** effect (no data in this trajectory).

**Evidence:**
- Trajectory H09: Clicking **I** (g1, value 0) flipped it to 1 (no other changes).
- Trajectory H09: Clicking **H** (g1, value 0) flipped it to 1 (no other changes).

---

#### Glyph g3
**Observed Behavior:**
- Clicking a **g3** cell with value **0** flips it to **1**, with **no effect on neighbors**.
- Clicking a **g3** cell with value **1** flips it to **0** and also flips the **left neighbor** (if it exists) to the opposite value (0→1 or 1→0).

**Application:**
- When clicking a **g3** cell:
  - If the cell is **0**, flip it to **1**.
  - If the cell is **1**, flip it to **0** and flip the **left neighbor** (if it exists) to the opposite value.

**Evidence:**
- Trajectory H09: Clicking **C** (g3, value 0) flipped it to 1 (no other changes).
- Trajectory H09: Clicking **B** (g3, value 1) flipped it to 0 and flipped **A** (left neighbor) from 0→1.
- Trajectory H09: Clicking **C** (g3, value 1) flipped it to 0 and flipped **B** (left neighbor) from 0→1.
- Trajectory H09: Clicking **D** (g3, value 1) flipped it to 0 (no left neighbor, so no neighbor change).

---

#### Glyph g2
**Observed Behavior:**
- **No clicks on g2 cells** in the provided trajectory. No evidence for transition rules.

**Application:**
- **Insufficient data** to determine rules for **g2**. Cannot infer behavior from this trajectory.

**Evidence:**
- Trajectory H09: No clicks on **E**, **F**, or **G** (g2 cells). No observations for g2.

---

### Summary
- **g1**: Flips self on 0. No data for 1.
- **g3**: Flips self on 0; flips self and left neighbor on 1.
- **g2**: No data in this trajectory.
