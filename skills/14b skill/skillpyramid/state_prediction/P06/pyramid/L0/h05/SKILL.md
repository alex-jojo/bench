---
name: state-prediction-p06-h05
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### Glyph g1
**Observations:**
- Clicking **I** (g1) when it was **1** (step 2): Flipped to **0**, no neighbors changed.
- Clicking **I** (g1) when it was **0** (step 4): Flipped to **1**, no neighbors changed.

**Rule:**
- **g1** always flips the **clicked cell** (regardless of original value) and **does not affect neighbors**.  
- **Supporting Evidence:** Trajectory H05, steps 2 and 4.

---

#### Glyph g2
**Observations:**
- Clicking **A** (g2) when it was **1** (step 1): Flipped to **0**, no neighbors changed.
- Clicking **C** (g2) when it was **0** (step 3): Flipped to **1** and **B** (left neighbor) flipped from **0** to **1**.
- Clicking **A** (g2) when it was **0** (step 5): Flipped to **1**, no neighbors changed.

**Rule:**
- **g2** behaves differently based on the **original value** of the clicked cell:
  - If **1**, flip the **clicked cell** only.
  - If **0**, flip the **clicked cell** and its **left neighbor** (if within bounds).
- **Supporting Evidence:** Trajectory H05, steps 1, 3, and 5.
- **Unresolved Case:** No data for g2 when clicked on **1** in positions where a **right neighbor** exists (e.g., middle columns). Assume left-only stencil applies.

---

#### Glyph g3
**Observations:**
- Clicking **F** (g3) when it was **1** (step 6): Flipped to **0**, no neighbors changed.

**Rule:**
- **g3** flips the **clicked cell** (regardless of original value) and **does not affect neighbors**.
- **Supporting Evidence:** Trajectory H05, step 6.
- **Unresolved Case:** No data for g3 when clicked on **0**. Assumed to flip the cell only (similar to g1).

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the original value** (0 or 1) of the clicked cell.
3. **Apply the rule:**
   - **g1**: Flip the clicked cell only.
   - **g2**:
     - If original value is **1**: Flip the cell only.
     - If original value is **0**: Flip the cell and its **left neighbor** (if within bounds).
   - **g3**: Flip the clicked cell only.
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1).
5. **Do not trigger chained clicks**; apply all changes simultaneously based on the original board state.

**Note:** The rule for **g3** when clicked on **0** is inferred from consistency with g1, but this remains untested.
