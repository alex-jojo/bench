---
name: state-prediction-p04-h07
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### **Glyph g1 (buttons D, G, I)**
- **Rule**: Clicking a `g1` cell toggles its value (0 → 1 or 1 → 0). No neighboring cells are affected.
- **Evidence**:
  - **Step 1**: Clicking D (g1, value 0) → D toggles to 1.
  - **Step 4**: Clicking D (g1, value 1) → D toggles to 0.
  - **Step 7**: Clicking I (g1, value 0) → I toggles to 1.
- **Application**: Clicking any `g1` cell inverts its value alone, regardless of its current state.

---

#### **Glyph g2 (buttons B, F, H)**
- **Rule**: Clicking a `g2` cell toggles its value (0 → 1 or 1 → 0). No neighboring cells are affected.
- **Evidence**:
  - **Step 2**: Clicking H (g2, value 1) → H toggles to 0.
  - **Step 5**: Clicking F (g2, value 0) → F toggles to 1.
- **Application**: Clicking any `g2` cell inverts its value alone, regardless of its current state.

---

#### **Glyph g3 (buttons A, C, E)**
- **Rule**: 
  - If a `g3` cell is **0** when clicked, it toggles **itself** and the **cell to its left** (if within bounds).
  - If a `g3` cell is **1** when clicked, the effect is **untested** (no evidence in this trajectory).
- **Evidence**:
  - **Step 3**: Clicking A (g3, value 0) → A toggles to 1 (no left cell, so only A changes).
  - **Step 6**: Clicking E (g3, value 0) → E and D (left neighbor) toggle from 0 → 1.
- **Application**: 
  - Click a `g3` cell with value 0 to toggle itself and its left neighbor (if exists).
  - **Unresolved**: The effect of clicking a `g3` cell with value 1 is not observed in this trajectory.

---

### Notes
- **Boundary Handling**: When a `g3` cell is on the leftmost column (e.g., A), only itself is toggled.
- **No Chained Effects**: Changes are applied simultaneously and do not trigger additional clicks.
- **Uncertainty**: The rule for `g3` when its value is 1 is not confirmed by this trajectory. Alternative explanations (e.g., toggling itself and the right neighbor) remain possible.
