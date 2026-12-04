---
name: state-prediction-p06-h09
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### **g1 (Glyph g1)**
- **Rule**: Clicking a g1 cell toggles its value (0 → 1 or 1 → 0). No neighboring cells are affected.
- **Evidence**: 
  - Step 1: Clicking I (g1, 0) → I becomes 1.
  - Step 5: Clicking G (g1, 0) → G becomes 1.
  - Step 8: Clicking I (g1, 1) → I becomes 0.
- **Application**: Toggle the clicked cell's value. No other changes.

---

#### **g2 (Glyph g2)**
- **Rule**: 
  - If the clicked cell is **0**, toggle it and its **right neighbor**.
  - If the clicked cell is **1**, toggle it and its **left neighbor**.
- **Evidence**:
  - Step 6: Clicking C (g2, 1) → C (1→0) and B (0→1).
  - Step 7: Clicking A (g2, 0) → A (0→1) and B (1→0).
- **Application**: 
  - For a clicked g2 cell, check its current value:
    - If **0**, toggle the cell and its right neighbor (if in bounds).
    - If **1**, toggle the cell and its left neighbor (if in bounds).

---

#### **g3 (Glyph g3)**
- **Rule**: 
  - If the clicked cell is **1**, toggle it alone.
  - If the clicked cell is **0**, toggle it and **one other cell** (pattern unclear from evidence).
- **Evidence**:
  - Step 2: Clicking D (g3, 0) → D (0→1) and I (0→1).
  - Step 3: Clicking F (g3, 0) → F (0→1) and E (0→1).
  - Step 4: Clicking B (g3, 1) → B (1→0) alone.
- **Application**: 
  - For a clicked g3 cell:
    - If **1**, toggle the cell.
    - If **0**, toggle the cell and **one other cell** (exact pattern not determined from given data; further observations required).

---

### Unresolved Cases
- **g3**: The pattern for toggling a second cell when clicked on **0** is inconsistent (e.g., D toggles I, F toggles E). Alternative explanations (e.g., row/column adjacency, diagonals) are possible but not confirmed by the given trajectory. Additional data would clarify this rule.
