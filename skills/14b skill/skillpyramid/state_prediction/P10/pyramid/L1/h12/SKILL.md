---
name: state-prediction-p10-h12
description: |
  Skill for Instance P10 with toggling operation reused
---

### Skill for Instance P10

#### **Glyph g1**
**Observations:**
- Clicking g1 cells toggles their value (0→1 or 1→0) **without affecting neighboring cells**.
  - Example: Clicking **H** (g1, 0) changed H to 1 (Trajectory H12, Step 1).
  - Clicking **D** (g1, 0) changed D to 1 (Step 2).
  - Clicking **H** (g1, 1) changed H to 0 (Step 3).
  - Clicking **B** (g1, 0) changed B to 1 (Step 4).

**Application:**
- When clicking a g1 cell, [reuse skill: toggle-cell-value | when: cell click | provides: toggle self value]. No other cells are affected.

---

#### **Glyph g2**
**Observations:**
- Only one observed click on a g2 cell (**F**, 0→1 in Step 6). The cell toggled to 1 with **no changes to neighboring cells**.
- **Unconfirmed**: Whether clicking a g2 cell when it is 1 would toggle it back (no data).

**Application:**
- Clicking a g2 cell [reuse skill: toggle-cell-value | when: cell click | provides: toggle self value]. **No evidence** of neighbor effects. This rule is **provisional** and requires further validation.

---

#### **Glyph g3**
**Observations:**
- Clicking a g3 cell toggles **itself and the cell to its left** (if within bounds).
  - Example: Clicking **I** (g3, 0) toggled **I** and **H** to 1 (Step 5).
  - Clicking **I** (g3, 1) toggled **I** and **H** to 0 (Step 7).

**Application:**
- When clicking a g3 cell, [reuse skill: toggle-cell-value | when: cell click | provides: toggle self value] and additionally toggle the cell to its left (if within board boundaries). For example, clicking **C** (row 1, column 3) would toggle **C** and **B**.

---

### **Unresolved Cases**
- **g2**: Only one observation exists (F, 0→1). Cannot confirm whether clicking a g2 cell when it is 1 toggles it back or affects neighbors.
- **g1/g3**: No evidence of chained effects (e.g., toggling a g1 cell affecting neighbors). All observed changes were isolated to the clicked cell or its immediate left neighbor (g3).
