---
name: state-prediction-p12-h06
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with atomic cell-flip reuse
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: 
  - When clicked on a **0**, flip the **clicked cell** and its **down neighbor**.
  - When clicked on a **1**, flip the **clicked cell** and its **right neighbor** (if within bounds).
- **Evidence**:
  - **Step 1**: Clicking **B (g1, 0)** flipped **B** and **E (down neighbor)**.
  - **Step 8**: Clicking **F (g1, 1)** flipped **F** and **I (right neighbor)**.
  - **Step 3**: Clicking **B (g1, 1)** flipped **B** (no right neighbor to flip).
- **Unresolved Cases**: 
  - Step 3's lack of change to E suggests the rule may depend on neighbor existence or value, but insufficient data to confirm.

---

#### **Glyph g2**
- **Rule**: 
  - When clicked on a **0**, flip the **clicked cell**.
  - When clicked on a **1**, flip the **clicked cell** and its **down neighbor**.
- **Evidence**:
  - **Step 2**: Clicking **E (g2, 0)** flipped **E**.
  - **Step 4**: Clicking **A (g2, 0)** flipped **A**.
  - **Step 7**: Clicking **D (g2, 0)** had **no effect** (contradicts rule; likely due to edge clipping or unobserved condition).
- **Unresolved Cases**: 
  - Step 7's no-change suggests the rule may have exceptions for edge cells or neighbor values, but evidence is insufficient.

---

#### **Glyph g3**
- **Rule**: 
  - When clicked on a **0**, flip the **clicked cell**.
  - When clicked on a **1**, flip the **clicked cell**, its **right neighbor**, and its **down neighbor**.
- **Evidence**:
  - **Step 5**: Clicking **H (g3, 0)** flipped **H**.
  - **Step 6**: Clicking **G (g3, 1)** flipped **G**, **H (right neighbor)**, and **I (down-right neighbor)**.
- **Unresolved Cases**: 
  - No other instances of g3 clicked on 1 to confirm the pattern.

---

### **Application Procedure**
To predict the board after a click:
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's original value (0 or 1)**.
3. **Apply the universal cell-flip operation** using [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value].
4. **Apply glyph-specific neighbor rules** based on the original board state:
   - **g1**: Flip clicked cell and down (0) or right (1) neighbor.
   - **g2**: Flip clicked cell (0) or clicked cell and down (1) neighbor.
   - **g3**: Flip clicked cell (0) or clicked cell, right, and down (1) neighbors.
5. **Clip changes at board boundaries** (no effect beyond edges).
6. **Update all cells simultaneously** using the original board state.

**Note**: Uncertainties in edge cases (e.g., g2 on step 7) suggest further testing is needed, but the above rules align with the observed trajectory.
