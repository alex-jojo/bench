---
name: state-prediction-p12-h15
description: |
  Skill for Instance P12 with shared cell-toggle operation
---

# Skill for Instance P12

#### Glyph g1
**Evidence:**
- Clicking **B** (g1, value 0) toggled **B**, **C**, and **E**.
- Clicking **I** (g1, value 0) toggled **I** (no right or below cells to toggle).

**Rule:**  
When a **g1** cell is clicked and its value is **0**, it toggles **itself**, the **cell to the right**, and the **cell below** (if within bounds).  
**Application:**  
- For a 3×3 grid, clicking a g1 cell at position (r, c) with value 0 will:  
  - [reuse skill: cell-toggle | when: cell is clicked | provides: toggle self value]  
  - Toggle (r, c+1) if c < 3  
  - Toggle (r+1, c) if r < 3  

**Unresolved:**  
No evidence for g1 when clicked on 1.

---

#### Glyph g2
**Evidence:**
- Clicking **D** (g2, value 1) toggled **E** (cell to the right).  
- Clicking **A** (g2, value 1) toggled **A** (itself).  

**Rule:**  
There is **inconsistent evidence** for g2. Clicking a **g2** cell with value **1** toggles **the cell to the right** in one case (D), but toggles **itself** in another (A).  
**Application:**  
- If the rule is toggling the **cell to the right** (as in the first case), then clicking a g2 cell with value 1 toggles the cell to the right (if within bounds).  
- However, the second case contradicts this. This discrepancy suggests a **potential error in analysis** or **position-dependent behavior**, which is not supported by the problem's assertion that all same-glyph buttons share the same rule.  

**Unresolved:**  
The rule for g2 when clicked on 1 is **uncertain** due to conflicting observations.

---

#### Glyph g3
**Evidence:**
- Clicking **G** (g3, value 0) toggled **G**.  
- Clicking **H** (g3, value 1) toggled **H**.  
- Clicking **C** (g3, value 0) toggled **C**.  

**Rule:**  
When a **g3** cell is clicked, it **toggles itself**, regardless of its value (0 or 1).  
**Application:**  
- [reuse skill: cell-toggle | when: cell is clicked | provides: toggle self value]  

**Unresolved:**  
No evidence for g3 when clicked on 1 (but all observed cases support toggling itself).  

---

### Summary
- **g1**: Toggle self (via [reuse skill: cell-toggle]), right, and below when clicked on 0 (confirmed by H15 steps 2 and 4).  
- **g3**: Toggle self (via [reuse skill: cell-toggle]) always (confirmed by H15 steps 3, 6, and 7).  
- **g2**: Inconsistent behavior (H15 steps 1 and 5). The rule for g2 when clicked on 1 is **unresolved**; further observations are needed.  

**Note:** The observed behavior for g2 may indicate a position-dependent rule, which contradicts the problem's premise. This skill is provisional and should be validated with additional data.
