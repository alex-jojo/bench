---
name: state-prediction-p11-h20
description: |
  Skill: State-Transition Rules for Glyphs in Instance P11 with Reused Cell Toggle
---

### Skill: State-Transition Rules for Glyphs in Instance P11

#### **g1: Toggle Below Cell on 0**
- **Rule**: When a `g1` button is clicked and its value is `0`, [reuse skill: cell-toggle | when: clicked cell is 0 | provides: toggle to 1] and set the cell directly below it (if within bounds) to `1`. If the cell below is out of bounds, only the clicked cell is toggled.
- **Evidence**:
  - **Step 1**: Clicking `F` (row 2, column 3, value `0`) toggles `F` to `1` and sets `I` (directly below) to `1`.
  - **Step 3**: Clicking `G` (row 3, column 1, value `0`) toggles `G` to `1` (no cell below).
- **Unresolved**: No examples of clicking a `g1` cell with value `1` exist to confirm the rule for `1`.

---

#### **g2: Set to 1 on 0**
- **Rule**: When a `g2` button is clicked and its value is `0`, [reuse skill: cell-toggle | when: clicked cell is 0 | provides: toggle to 1]. No other cells are affected.
- **Evidence**:
  - **Step 6**: Clicking `E` (row 2, column 2, value `0`) toggles `E` to `1`.
- **Unresolved**: No examples of clicking a `g2` cell with value `1` exist to confirm the rule for `1`.

---

#### **g3: Toggle Right Cell on Any Value**
- **Rule**: When a `g3` button is clicked, [reuse skill: cell-toggle | when: clicked cell is 0 or 1 | provides: toggle clicked cell] and toggle the cell directly to its right (if within bounds). If the right cell is out of bounds, only the clicked cell is toggled.
- **Evidence**:
  - **Step 2**: Clicking `H` (row 3, column 2, value `1`) toggles `H` to `0` and `I` (right) to `0`.
  - **Step 4**: Clicking `H` (row 3, column 2, value `0`) toggles `H` to `1` and `I` to `0`.
  - **Step 5**: Clicking `A` (row 1, column 1, value `0`) toggles `A` to `1` and `B` (right) to `1`. However, the observed result shows `B` remains `0`, which **conflicts** with this rule. This discrepancy may indicate a boundary or positional exception, but no further data is available to resolve it.
- **Unresolved**: The behavior of `g3` when clicking `A` (step 5) contradicts the proposed rule, suggesting an untested edge case or alternative rule for certain positions.

---

### Application Procedure
- **For g1**: Click a `g1` cell. If it is `0`, [reuse cell-toggle] and set the cell and the one below to `1`. If it is `1`, the rule is untested.
- **For g2**: Click a `g2` cell. If it is `0`, [reuse cell-toggle]. If it is `1`, the rule is untested.
- **For g3**: Click a `g3` cell. [reuse cell-toggle] and toggle the cell and the one to its right. If the right cell is out of bounds, toggle only the clicked cell.

**Note**: The rule for `g3` may have exceptions for edge cells (e.g., `A`), but this requires further testing. The rules for `g1` and `g2` are supported by the trajectory, but their behavior when clicking `1` is untested.
