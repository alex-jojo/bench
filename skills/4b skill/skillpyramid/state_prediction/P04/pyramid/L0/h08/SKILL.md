---
name: state-prediction-p04-h08
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**
- **Rule**: When a cell with glyph **g1** is clicked, it **flips** (0 → 1 or 1 → 0). **No neighbors are affected**.
- **Applicability**: This rule applies to all cells with glyph **g1**, regardless of their position or surrounding cells.
- **Evidence**: 
  - Clicking **G** (g1, 0 → 1) and **I** (g1, 1 → 0) in the trajectory resulted in no changes to neighboring cells.
  - No observed changes to neighbors when g1 was clicked.

#### **g3**
- **Rule**: When a cell with glyph **g3** is clicked:
  - If the cell is **1**, it **flips to 0** and **flips the left neighbor** if it is **0**.
  - If the cell is **0**, it **flips to 1** and **does not affect the left neighbor**.
- **Applicability**: This rule applies to all cells with glyph **g3**, specifically affecting the **left neighbor** (row above, column left).
- **Evidence**:
  - Clicking **E** (g3, 1 → 0) flipped **E** and **D** (left neighbor, 0 → 1).
  - Clicking **E** (g3, 0 → 1) flipped **E** but **D** (left neighbor, 1 → 1) remained unchanged.
  - The rule is consistent with observed changes in the trajectory.

#### **g2**
- **Rule**: When a cell with glyph **g2** is clicked:
  - If the cell is **1**, it **flips to 0** and **flips the down neighbor** if it is **1**.
  - If the cell is **0**, it **flips to 1** and **does not affect the down neighbor**.
- **Applicability**: This rule applies to all cells with glyph **g2**, specifically affecting the **down neighbor** (row below, column same).
- **Evidence**:
  - Clicking **B** (g2, 1 → 0) flipped **B** and **E** (down neighbor, 1 → 0).
  - Clicking **B** (g2, 0 → 1) flipped **B** but **E** (down neighbor, 1 → 1) remained unchanged.
  - The rule is consistent with observed changes in the trajectory.

---

### **Unresolved Cases**
- **Boundary Conditions**: The rules assume the left/down neighbor exists. If a cell is on the edge of the board (e.g., **A**, **D**, **G**), the left/down neighbor may not exist, and the rule would not apply. However, the trajectory does not include such cases, so this remains untested.
- **Other Glyphs**: The rules for g1, g3, and g2 are derived from the observed trajectory. No evidence exists for other glyphs (e.g., g2 affecting other neighbors or g3 affecting other directions).

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the current state** of the clicked cell (0 or 1).
3. **Apply the rule**:
   - **g1**: Flip the cell. No neighbors change.
   - **g3**: If the cell is 1 → flip to 0 and flip the left neighbor if it is 0. If the cell is 0 → flip to 1 and leave the left neighbor unchanged.
   - **g2**: If the cell is 1 → flip to 0 and flip the down neighbor if it is 1. If the cell is 0 → flip to 1 and leave the down neighbor unchanged.
4. **Simultaneously update all cells** based on the original state before the click, using the neighbor_table for the glyph and stencil (left/down for g3/g2, none for g1).
