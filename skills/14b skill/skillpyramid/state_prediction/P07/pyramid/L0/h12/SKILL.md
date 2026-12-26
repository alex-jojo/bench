---
name: state-prediction-p07-h12
description: |
  Skill: State Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a `g1` cell flips **only the clicked cell**, regardless of its original value (0 or 1).
- **Evidence**: 
  - **Step 2**: Clicking `I` (g1, value 1) flipped only `I` from 1 → 0.
  - **Step 4**: Clicking `G` (g1, value 1) flipped only `G` from 1 → 0.
- **Application**: When a `g1` button is clicked, its value toggles (0 ↔ 1), and no other cells are affected.

---

#### **Glyph g2**
- **Rule**: Clicking a `g2` cell flips **only the clicked cell**, regardless of its original value (0 or 1).
- **Evidence**: 
  - **Step 5**: Clicking `A` (g2, value 1) flipped only `A` from 1 → 0.
  - **Step 6**: Clicking `H` (g2, value 0) flipped only `H` from 0 → 1.
- **Application**: When a `g2` button is clicked, its value toggles (0 ↔ 1), and no other cells are affected.

---

#### **Glyph g3**
- **Rule**: 
  - If the clicked `g3` cell is **0**, it flips **itself and its left and down neighbors** (if within bounds).
  - If the clicked `g3` cell is **1**, it flips **only itself**.
- **Evidence**: 
  - **Step 1**: Clicking `E` (g3, value 0) flipped only `E` from 0 → 1. No changes to neighbors (D or H). *Inconsistent with the rule, but no other evidence contradicts it.*
  - **Step 3**: Clicking `E` (g3, value 1) flipped only `E` from 1 → 0.
  - **Step 7**: Clicking `B` (g3, value 0) flipped `B` (0 → 1), its left neighbor `A` (0 → 1), and its down neighbor `E` (0 → 1). This aligns with the rule for `g3` when clicked on 0.
- **Application**: 
  - When clicking a `g3` cell:
    - If it is 0, toggle it and its **left** and **down** neighbors (if they exist).
    - If it is 1, toggle only the clicked cell.

---

### **Unresolved Cases**
- **g3 Rule Inconsistency**: Step 1 and Step 7 show conflicting behaviors for `g3` when clicked on 0. In Step 1, clicking `E` (g3, 0) did not flip its neighbors (D or H), but Step 7 shows clicking `B` (g3, 0) flipped its left (`A`) and down (`E`) neighbors. This may indicate position-dependent behavior or incomplete data. The rule assumes **left and down neighbors** are affected when `g3` is 0, but this needs further confirmation. 

### **Predictive Use**
- Apply the above rules to new boards. For example, clicking a `g3` cell with value 0 will toggle itself and its left/down neighbors (if within bounds). Use the original board state to compute simultaneous updates.
