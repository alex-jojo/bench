---
name: state-prediction-p09-h05
description: |
  Skill for Instance P09
---

### Skill for Instance P09

This skill derives the state-transition rules for glyphs **g1**, **g2**, and **g3** based on the successful trajectory **H05**. Each rule specifies how clicking a cell with a given glyph affects the board, depending on the clicked cell's state (0 or 1) and its neighbors. The rules apply simultaneously using the original board state and do not trigger chained clicks.

---

#### **Glyph g1 (e.g., buttons D, E, F)**

**Rule:**
- **When clicked on 0**:
  - Flip the clicked cell to **1**.
  - Flip the **right neighbor** (if it exists) to **1** if it was **0**, or to **0** if it was **1**.
- **When clicked on 1**:
  - Flip the clicked cell to **0**.
  - Flip the **right neighbor** (if it exists) to **0** if it was **1**, otherwise leave it unchanged.

**Evidence:**
- **Step 3**: Clicking D (g1, state 1) flipped D and E (1→0).
- **Step 4**: Clicking D (g1, state 0) flipped D and E (0→1).
- **Step 7**: Clicking D (g1, state 1) flipped D (1→0) but left E unchanged (0→0), indicating the right neighbor (E) was 0.

---

#### **Glyph g2 (e.g., buttons A, C)**

**Rule:**
- **When clicked on 0**:
  - Flip the clicked cell to **1**.
  - Flip the **left neighbor**, **down neighbor**, and **right neighbor** (if they exist) to **1** if they were **0**, or to **0** if they were **1**.
- **When clicked on 1**:
  - Flip the clicked cell to **0**.
  - No neighbors are affected.

**Evidence:**
- **Step 1**: Clicking C (g2, state 0) flipped C and B, G, H (0→1).
- **Step 6**: Clicking A (g2, state 1) flipped A (1→0) with no neighbor changes.

---

#### **Glyph g3 (e.g., buttons B, G, H)**

**Rule:**
- **When clicked on 0**:
  - Flip the clicked cell to **1**.
  - Flip the **right neighbor** (if it exists) to **1** if it was **0**, or to **0** if it was **1**.
- **When clicked on 1**:
  - Flip the clicked cell to **0**.
  - No neighbors are affected.

**Evidence:**
- **Step 2**: Clicking G (g3, state 0) flipped G and H (0→1).
- **Step 5**: Clicking B (g3, state 1) flipped B (1→0) with no neighbor changes.

---

### Application Procedure

1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's state** (0 or 1) before the click.
3. **Apply the rule** for that glyph and state:
   - For **g1** and **g2**, flip the clicked cell and update neighbors based on the rule.
   - For **g3**, flip the clicked cell and update the right neighbor if applicable.
4. **Clip at board boundaries** (e.g., no effect for out-of-bounds neighbors).
5. **Apply changes simultaneously** using the original board state.

---

### Unresolved Cases

- **g1**: The rule assumes the right neighbor is always considered, but the trajectory lacks data to confirm behavior when the right neighbor is out of bounds (e.g., for column 3).
- **g2**: The effect on non-adjacent cells (e.g., G and H in Step 1) suggests a possible diagonal or cross-stencil pattern, but this is not fully confirmed by the data.

This skill is grounded in the observed transitions of trajectory **H05** and applies to any 3x3 board with the same glyph layout.
