---
name: state-prediction-p05-h09
description: |
  Skill for Instance P05
---

### Skill for Instance P05

#### Glyph g1
**Evidence:**
- Clicking g1 when it was **1** (step 2: H) flipped the clicked cell to **0** with no neighbor changes.
- Clicking g1 when it was **0** (step 5: F) flipped the clicked cell to **1** and the **down neighbor** (I) from **1 → 0**.
- Clicking g1 when it was **0** (step 4: B) showed **no change**, contradicting the pattern. This may indicate an untested case or a boundary condition.

**Rule:**
- **When clicked is 1**: Flip the clicked cell (self).
- **When clicked is 0**: Flip the clicked cell and the **down neighbor** (if it exists).

**Application:**
- Identify the clicked cell's value.
- If **1**, flip the cell.
- If **0**, flip the cell and its **down neighbor** (clip at boundaries).

---

#### Glyph g2
**Evidence:**
- Clicking g2 when it was **0** (step 1: C) flipped it to **1**.
- Clicking g2 when it was **0** (step 3: C) showed **no change**, conflicting with the prior pattern.

**Rule:**
- **When clicked is 0**: Flip the clicked cell (self).
- **When clicked is 1**: Unclear (no evidence provided).

**Application:**
- If the clicked cell is **0**, flip it.
- If the clicked cell is **1**, no rule is confirmed (unresolved case).

---

#### Glyph g3
**Evidence:**
- Clicking g3 when it was **1** (step 6: D) flipped it to **0** and the **right neighbor** (E) from **1 → 0**.

**Rule:**
- **When clicked is 1**: Flip the clicked cell and the **right neighbor** (if it exists).

**Application:**
- Identify the clicked cell's value.
- If **1**, flip the cell and its **right neighbor** (clip at boundaries).

---

### Summary
- **g1**: Flip self on **1**, self + down neighbor on **0** (step 4 may be an exception).
- **g2**: Flip self on **0** (step 3 contradiction unresolved).
- **g3**: Flip self + right neighbor on **1**.

**Unresolved Cases:**
- g2's behavior when clicked is **1**.
- g1's behavior in step 4 (no change on 0-click).
