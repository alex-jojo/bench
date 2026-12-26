

### Skill for Instance P01

#### **Glyph g1**
- **Rule**: Clicking a `g1` button toggles its own value (0 ↔ 1), with **no effect on neighbors**.
- **Supporting Evidence**:
  - **H01**: Clicking H (g1) when it was 0 flipped it to 1. Clicking A (g1) when it was 1 flipped it to 0.
  - **H07**: Clicking I (g1) when it was 0 flipped it to 1. Clicking H (g1) when it was 0 flipped it to 1.
  - **H17**: Clicking A (g1) when it was 1 flipped it to 0. Clicking A again when it was 0 flipped it back to 1.
- **Application**: When a `g1` button is clicked, its value is flipped. No other cells are affected.

---

#### **Glyph g2**
- **Rule**: Clicking a `g2` button toggles its own value (0 ↔ 1), with **no effect on neighbors**.
- **Supporting Evidence**:
  - **H01**: Clicking E (g2) when it was 0 flipped it to 1.
  - **H02**: Clicking D (g3) is not relevant here. For `g2`, see:
    - **H08**: Clicking E (g2) when it was 1 flipped it to 0.
    - **H17**: Clicking G (g2) when it was 1 flipped it to 0.
  - **H07**: Clicking G (g2) when it was 1 flipped it to 0.
- **Application**: When a `g2` button is clicked, its value is flipped. No other cells are affected.

---

#### **Glyph g3**
- **Rule**: Clicking a `g3` button toggles its own value (0 ↔ 1) **and flips its left neighbor** (if it exists) **only if the clicked cell was 1**. If the clicked cell was 0, **no neighbors are affected**.
- **Supporting Evidence**:
  - **H07**: Clicking C (g3) when it was 1 flipped itself to 0 and its left neighbor B from 1 to 0.
  - **H03**: Clicking D (g3) when it was 1 flipped itself to 0, but its left neighbor A (0) was unchanged.
  - **H11**: Clicking D (g3) when it was 1 flipped itself to 0, but its left neighbor A (0) was unchanged.
- **Application**: When a `g3` button is clicked:
  - If the cell is **1**, toggle itself and its **left neighbor** (if it exists).
  - If the cell is **0**, toggle only itself.
  - **Boundary Note**: If the cell is on the leftmost column, the left neighbor does not exist, so only the cell is toggled.

---

### **Unresolved Cases**
- **g3**: The rule for right neighbors (when the clicked cell is 0) is not confirmed due to insufficient data. The observed behavior for `g3` when the cell is 0 only shows self-toggling, but no evidence of neighbor effects. Further data would be needed to confirm if right neighbors are affected in such cases.