---
name: state-prediction-p07-h17
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**
- **Rule**: Clicking a **g1** button **flips the clicked cell** (0 → 1 or 1 → 0) and **does not affect any neighbors**.
- **Supporting Evidence**:
  - **Step 2**: Clicking **C (g1)** when it was **1** flipped it to **0** (from `001101001` → `000101001`). No other cells changed.
  - **Step 5**: Clicking **C (g1)** again when it was **0** flipped it to **1** (from `100001001` → `101001001`). No other cells changed.
- **Unresolved Cases**: No evidence of neighbor effects when clicking **g1**. The rule is fully supported by observed transitions.

---

#### **Glyph g2**
- **Rule**: Clicking a **g2** button **flips the clicked cell** (0 → 1 or 1 → 0) and **does not affect any neighbors**.
- **Supporting Evidence**:
  - **Step 4**: Clicking **A (g2)** when it was **0** flipped it to **1** (from `000001001` → `100001001`). No other cells changed.
  - **Step 6**: Clicking **F (g2)** when it was **1** flipped it to **0** (from `101001001` → `101000001`). No other cells changed.
  - **Step 7**: Clicking **H (g2)** when it was **0** flipped it to **1** (from `101000001` → `101000010`). No other cells changed.
- **Unresolved Cases**: None. The rule is fully supported by observed transitions.

---

#### **Glyph g3**
- **Rule**: Clicking a **g3** button **flips the clicked cell** if it was **1**, and also **flips the left neighbor** (if it exists). If the clicked cell was **0**, the effect is **unknown** (no observed transitions).
- **Supporting Evidence**:
  - **Step 1**: Clicking **E (g3)** when it was **1** flipped it to **0** and flipped its **left neighbor D** (from `0` → `1`) (from `001011001` → `001101001`).
  - **Step 3**: Clicking **D (g3)** when it was **1** flipped it to **0**. No left neighbor existed (D is the leftmost cell in its row), so no other changes (from `001101001` → `000001001`).
- **Unresolved Cases**: No observed transitions when a **g3** cell was **0** and clicked. The rule applies only to the **1 → 0** case.

---

### **Application Procedure**
1. **Identify the clicked button's glyph** (g1, g2, or g3).
2. **Check the original value** of the clicked cell (0 or 1).
3. **Apply the rule**:
   - **g1 or g2**: Flip the clicked cell only.
   - **g3**: If the clicked cell was **1**, flip it and its **left neighbor** (if within bounds). If the clicked cell was **0**, no action is defined (based on observed evidence).
4. **Update all affected cells simultaneously** using the original board state before any changes.

---

### **Notes**
- The rules for **g1** and **g2** are fully determined by observed transitions.
- The rule for **g3** is **partially defined**: only the effect of clicking a **1** is known. The behavior for clicking a **0** remains **unresolved** due to lack of evidence in this trajectory.
