---
name: state-prediction-p06-h15
description: |
  Provisional Skill for Instance P06
---

### Provisional Skill for Instance P06

#### Glyph g1
**Observations:**
- **Step 3:** Clicking **E (g1)** when it was **0** toggled it to **1** (no neighbors changed).
- **Step 6:** Clicking **I (g1)** when it was **1** had **no effect** (board state unchanged).

**Rule:**  
Clicking a **g1** cell toggles its value **only if it is 0** (from 0 to 1). If the cell is **1**, no change occurs.  
**Evidence:**  
- Step 3 (E:0 → 1) and Step 6 (I:1 → 1).  
**Uncertainty:**  
- Only one example of a g1 cell being 1 (Step 6) and no other g1 clicks. Cannot confirm if this rule holds universally.  
**Application:**  
- When clicking a g1 cell, check its current value. If **0**, toggle to **1**. If **1**, leave unchanged.

---

#### Glyph g2
**Observations:**  
- **Step 4:** Clicking **A (g2)** when it was **1** toggled it to **0** (no neighbors changed).  
- **Step 7:** Clicking **A (g2)** when it was **0** toggled it to **1** (no neighbors changed).  

**Rule:**  
Clicking a **g2** cell **always toggles its value** (0 ↔ 1), regardless of its current state.  
**Evidence:**  
- Step 4 (A:1 → 0) and Step 7 (A:0 → 1).  
**Application:**  
- When clicking a g2 cell, **toggle its value** (0 ↔ 1). No neighbor changes observed.

---

#### Glyph g3
**Observations:**  
- **Step 1:** Clicking **D (g3)** when it was **1** toggled it to **0** (no neighbors changed).  
- **Step 2:** Clicking **F (g3)** when it was **0** toggled it to **1** (no neighbors changed).  
- **Step 5:** Clicking **D (g3)** when it was **0** toggled it to **1** (no neighbors changed).  

**Rule:**  
Clicking a **g3** cell **always toggles its value** (0 ↔ 1), regardless of its current state.  
**Evidence:**  
- Steps 1, 2, and 5 (D and F toggled on both 0 and 1).  
**Application:**  
- When clicking a g3 cell, **toggle its value** (0 ↔ 1). No neighbor changes observed.

---

### Summary
- **g1:** Toggles only if the cell is 0 (uncertainty remains for 1s).  
- **g2 & g3:** Always toggle the clicked cell (0 ↔ 1), no neighbor effects observed.  
- **Unresolved Cases:**  
  - No evidence for neighbor effects for any glyph.  
  - g1's behavior when clicked on 1 is untested (only one example).  
  - Rules are based on single examples for g1 and two examples for g2/g3.
