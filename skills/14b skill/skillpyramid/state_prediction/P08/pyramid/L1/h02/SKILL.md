---
name: state-prediction-p08-h02
description: |
  Skill: State Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**
**Observations:**
- **Step 2 (H02):** Clicking **I (g1)** when it was **0** flipped it to **1**. No other cells changed.
- **Step 5 (H02):** Clicking **I (g1)** when it was **1** flipped it to **0**. No other cells changed.

**Rule:**
- Clicking a **g1** cell **toggles its value** (0 → 1 or 1 → 0). This is confirmed for both 0 and 1 states.

**Application:**
- When a **g1** cell is clicked, [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value (0 ↔ 1)]. No boundary effects or neighbor changes are observed.

---

#### **Glyph g2**
**Observations:**
- **Step 1 (H02):** Clicking **C (g2)** when it was **1** flipped it to **0**. No other cells changed.
- **Step 3 (H02):** Clicking **G (g2)** when it was **1** flipped it to **0**. No other cells changed.
- **Step 4 (H02):** Clicking **D (g2)** when it was **0** flipped it to **1**. No other cells changed.
- **Step 8 (H02):** Clicking **D (g2)** when it was **0** flipped it to **1**. No other cells changed.

**Rule:**
- Clicking a **g2** cell **toggles its value** (0 → 1 or 1 → 0). This is confirmed for both 0 and 1 states.

**Application:**
- When a **g2** cell is clicked, [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value (0 ↔ 1)]. No boundary effects or neighbor changes are observed.

---

#### **Glyph g3**
**Observations:**
- **Step 6 (H02):** Clicking **H (g3)** when it was **0** flipped it to **1**. No other cells changed.
- **Step 7 (H02):** Clicking **A (g3)** when it was **0** flipped it to **1**. No other cells changed.

**Rule:**
- Clicking a **g3** cell **toggles its value** (0 → 1 or 1 → 0) **when it is 0**. However, **no evidence exists** for the behavior when a **g3** cell is **1**. This remains untested.

**Application:**
- When a **g3** cell is clicked, [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value (0 ↔ 1)] **if the cell is 0**. The behavior for **g3** cells with value **1** is **untested** and **not confirmed**.

---

### **Summary**
- **g1** and **g2** have confirmed toggle rules (0 ↔ 1) with no neighbor effects.
- **g3** has a confirmed toggle rule for 0 → 1, but the behavior for **g3** cells with value **1** is **untested** and **unresolved**.
- All observed transitions align with [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value (0 ↔ 1)] as the base operation, with glyph-specific constraints applied afterward.
