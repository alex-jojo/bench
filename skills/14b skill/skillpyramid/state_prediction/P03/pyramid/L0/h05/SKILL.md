---
name: state-prediction-p03-h05
description: |
  Skill: State Transition Rules for Glyphs g1, g2, g3
---

### Skill: State Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked:
  - If the clicked cell is **0**, it flips to **1**. No neighbors are affected.
  - If the clicked cell is **1**, the rule is **not tested** in the provided trajectory.
- **Evidence**:
  - Step 7 (clicking H): H was **0** before the click and became **1**. No other cells changed. This confirms the rule for `g1` when clicked on **0**.
- **Uncertainty**: The rule for `g1` when clicked on **1** is **untested** in this instance.

---

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked:
  - If the clicked cell is **0**, it flips to **1**. No neighbors are affected.
  - If the clicked cell is **1**, it flips to **0**, and its **up** and **left** neighbors are also flipped.
- **Evidence**:
  - Step 3 (clicking F): F was **0** before the click and became **1**. No other cells changed. Confirms the rule for `g2` when clicked on **0**.
  - Step 6 (clicking F): F was **1** before the click and became **0**. Its **up** neighbor (C) and **left** neighbor (E) were also flipped from **1** to **0**. This supports the rule for `g2` when clicked on **1**.
- **Uncertainty**: Step 5 (clicking A) contradicts this rule, as A was **0** before the click but remained **0** after. This suggests either an error in the trajectory or an unobserved condition (e.g., boundary clipping).

---

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked:
  - If the clicked cell is **1**, it flips to **0**, and its **right** neighbor is also flipped.
- **Evidence**:
  - Step 2 (clicking D): D was **1** before the click and became **0**. Its **right** neighbor (E) was **1** and became **0**. This supports the rule.
  - Step 4 (clicking D): D was **1** before the click and became **0**. Its **right** neighbor (E) was **0** and became **1**. This confirms the rule, as the right neighbor flips regardless of its original value.
  - Step 1 (clicking G): G was **1** before the click and became **0**. Its **right** neighbor (H) was **0** and remained **0**. This contradicts the rule, suggesting a possible boundary clipping or an unobserved condition.
- **Uncertainty**: Step 1 shows inconsistency. The rule may only apply when the **right** neighbor exists within the board boundaries, but this is not explicitly confirmed.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's value** (0 or 1) before the click.
3. **Apply the rule**:
   - For **g1** on **0**: Flip the clicked cell.
   - For **g2** on **0**: Flip the clicked cell.
     - For **g2** on **1**: Flip the clicked cell and its **up** and **left** neighbors.
   - For **g3** on **1**: Flip the clicked cell and its **right** neighbor (if within bounds).
4. **Clip at board boundaries** (ignore out-of-bounds neighbors).
5. **Update the board state** using the original values of all cells before the click.

---

### **Unresolved Cases**
- **g1 on 1**: No observed examples.
- **g3 on 1 (step 1)**: Inconsistent behavior (no neighbor flip).
- **g2 on 0 (step 5)**: Contradicts the rule (no flip observed). May require further testing.
