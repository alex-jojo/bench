---
name: state-prediction-p05-h12
description: |
  Skill for Instance P05
---

# Skill for Instance P05

## Glyph g1 Rules
- **Observed Condition**: Clicking a `g1` cell with value **1**.
- **Effect**: Flips the clicked cell and its **down** neighbor (if within bounds).
- **Evidence**: Step 3 of trajectory H12 (clicking B, which was 1, flipped B and E).
- **Unresolved**: No observations for clicking `g1` on 0. Cannot confirm behavior for 0.

---

## Glyph g2 Rules
- **Observed Condition**: Clicking a `g2` cell with value **1**.
- **Effect**: Flips only the clicked cell.
- **Evidence**: Steps 1 (clicking A) and 6 (clicking C) of trajectory H12.
- **Unresolved**: No observations for clicking `g2` on 0. Cannot confirm behavior for 0.

---

## Glyph g3 Rules
- **Observed Condition 1**: Clicking a `g3` cell with value **0**.
  - **Effect**: Flips only the clicked cell.
  - **Evidence**: Step 2 of trajectory H12 (clicking I).
- **Observed Condition 2**: Clicking a `g3` cell with value **1**.
  - **Effect**: Flips the clicked cell and its **right** neighbor (if within bounds).
  - **Evidence**: Step 4 (clicking D, right neighbor E) and Step 5 (clicking I, no right neighbor).
- **Boundary Handling**: If the right neighbor is out of bounds (e.g., column 3), only the clicked cell is flipped.

---

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell.
2. **Check Clicked Value**:
   - For **g1**: If value is 1, flip the cell and its down neighbor.
   - For **g2**: If value is 1, flip the cell.
   - For **g3**: If value is 0, flip the cell; if value is 1, flip the cell and its right neighbor (if within bounds).
3. **Apply Simultaneously**: Use original values of all cells before applying changes.
4. **Boundary Clipping**: Ignore out-of-bound neighbors (e.g., right of column 3).

---

## Notes
- **Unresolved Cases**: Rules for `g1` and `g2` when clicked on 0 are unknown based on this trajectory.
- **No Chained Clicks**: Changes are applied in isolation; subsequent clicks are not triggered by this step.
