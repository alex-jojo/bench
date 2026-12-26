---
name: state-prediction-p12-h08
description: |
  Provisional Skill for Instance P12 with shared toggle operation
---

### Provisional Skill for Instance P12

#### **Glyph g1**
**Observations:**
- **Step 2:** Clicking **I (g1)** when it was **1** changed **I** to **0**. No other cells changed.
- **No evidence** for g1 when it is **0**.

**Rule:**
- When a **g1 cell is 1**, clicking it **flips the cell to 0**. No neighboring cells are affected.
- **Unresolved:** Behavior when a g1 cell is **0** is **untested**.

---

#### **Glyph g2**
**Observations:**
- **Step 3:** Clicking **E (g2)** when it was **0** changed **E** and **B** to **1**. 
  - **B** is directly above **E** (row 1, column 2).
  - **E** is the clicked cell (row 2, column 2).

**Rule:**
- When a **g2 cell is 0**, clicking it **flips the cell to 1** and **the cell directly above it to 1**.
- **Unresolved:** Behavior when a g2 cell is **1** is **untested**.

---

#### **Glyph g3**
**Observations:**
- **Step 1:** Clicking **H (g3)** when it was **1** changed **H** to **0**. No other cells changed.
- **Step 4:** Clicking **G (g3)** when it was **1** changed **G** and **H** to **0**.

**Rule:**
- When a **g3 cell is 1**, clicking it **flips the cell to 0** and **the cell to the right (if within bounds)** to **0**.
  - **Step 4** supports this (G → H).
  - **Step 1** contradicts this (H → no change to I). This inconsistency suggests **position-dependent behavior** or **insufficient data**.
- **Unresolved:** Behavior when a g3 cell is **0** is **untested**. The discrepancy in Step 1 and Step 4 requires further validation.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's state (0 or 1)** before the click.
3. **Apply the corresponding rule**:
   - **g1 (1 → 0):** [reuse skill: cell-toggle | when: g1 cell is 1 | provides: toggle cell value]. No neighboring cells are affected.
   - **g2 (0 → 1):** [reuse skill: cell-toggle | when: g2 cell is 0 | provides: toggle cell value]. Also flip the cell directly above.
   - **g3 (1 → 0):** [reuse skill: cell-toggle | when: g3 cell is 1 | provides: toggle cell value]. Also flip the cell to the right (if in bounds).
4. **Clip changes at board boundaries** and apply all updates **simultaneously** using the original board state.
5. **Do not trigger chained clicks** or consider future interactions.

---

### Notes
- The **g3 rule** has **inconsistent evidence** (Step 1 vs. Step 4). Further testing is required to resolve this ambiguity.
- **Untested conditions** (g1/0, g2/1, g3/0) remain **uncertain**. The current skill applies only to the observed cases.
