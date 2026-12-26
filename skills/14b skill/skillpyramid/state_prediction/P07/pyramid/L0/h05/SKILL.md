---
name: state-prediction-p07-h05
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**
**Evidence:**
- **Step 1:** Clicking **I** (g1, original value 0) flipped I to 1. No neighbors changed.
- **Step 4:** Clicking **G** (g1, original value 1) flipped G to 0. No neighbors changed.

**Rule:**
- When clicked, **g1 always flips the clicked cell** (regardless of its original value: 0 → 1 or 1 → 0).
- **No neighbors are affected** by clicking g1.

**Unresolved:**
- No evidence for g1 clicked on 0 or 1 affecting neighbors. The rule is fully supported by the observed steps.

---

#### **Glyph g2**
**Evidence:**
- **Step 2:** Clicking **F** (g2, original value 1) flipped F to 0. No neighbors changed (no right neighbor exists).
- **Step 3:** Clicking **H** (g2, original value 1) flipped H to 0 and its **right neighbor I** (original 1) to 0.

**Rule:**
- When clicked on **1**, **g2 flips the clicked cell and its right neighbor** (if the neighbor exists).
- **No evidence for g2 clicked on 0** (no steps where g2 was 0 and clicked).

**Unresolved:**
- The rule for g2 when clicked on **0** is **untested**. Cannot infer behavior for this case.

---

#### **Glyph g3**
**Evidence:**
- **Step 5:** Clicking **D** (g3, original value 1) flipped D to 0. No neighbors changed (no left neighbor exists).
- **Step 6:** Clicking **E** (g3, original value 1) flipped E to 0 and its **left neighbor D** (original 0) to 1.

**Rule:**
- When clicked on **1**, **g3 flips the clicked cell and its left neighbor** (if the neighbor exists).
- **No evidence for g3 clicked on 0** (no steps where g3 was 0 and clicked).

**Unresolved:**
- The rule for g3 when clicked on **0** is **untested**. Cannot infer behavior for this case.

---

### Application Procedure
1. **Identify the glyph** of the clicked button.
2. **Check the original value** (0 or 1) of the clicked cell.
3. **Apply the rule** for that glyph and original value:
   - **g1**: Flip the clicked cell only.
   - **g2 (original 1)**: Flip the clicked cell and its right neighbor (if exists).
   - **g3 (original 1)**: Flip the clicked cell and its left neighbor (if exists).
4. **Clip at board boundaries** (no out-of-bounds neighbors).
5. **Apply all changes simultaneously** using the original board state.

---

### Limitations
- **g2 and g3** have **untested cases** when clicked on **0**. Their behavior in such scenarios is **unknown**.
- The rules are inferred from a **single trajectory** and may not generalize to all possible boards or goals.
