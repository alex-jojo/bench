

# Reusable Skill for Glyph Transition Rules

## Overview
This skill infers the transition rules for the glyphs `g1`, `g2`, and `g3` based on observed trajectories. The rules are derived from how clicks on cells with these glyphs affect the board state, considering the original values of the clicked cell and its neighbors.

---

## Glyph Transition Rules

### **g1**
- **Rule**: Clicking a `g1` cell flips its value.
- **Evidence**:
  - **Trajectory H06**: Clicking `I` (g1) changed `0` → `1`.
  - **Trajectory H16**: Clicking `G` (g1) changed `1` → `0`.
  - **Trajectory H18**: Clicking `G` (g1) changed `1` → `0`.
  - **Trajectory H19**: Clicking `C` (g1) changed `1` → `0`.
- **Application**: Always flip the clicked `g1` cell regardless of its original value.

---

### **g2**
- **Rule**: Clicking a `g2` cell flips its value and its **left neighbor** (if it exists).
- **Evidence**:
  - **Trajectory H01**: Clicking `C` (g2) changed `1` → `0` and flipped `B` (left neighbor) from `0` → `1`.
  - **Trajectory H02**: Clicking `C` (g2) changed `0` → `1` and flipped `B` (left neighbor) from `0` → `1`.
  - **Trajectory H05**: Clicking `A` (g2) changed `1` → `0` (no left neighbor, so only itself was flipped).
- **Application**: Flip the clicked `g2` cell and its left neighbor (if within bounds).

---

### **g3**
- **Rule**: Clicking a `g3` cell flips its value.
- **Evidence**:
  - **Trajectory H03**: Clicking `B` (g3) changed `1` → `0`.
  - **Trajectory H04**: Clicking `B` (g3) changed `1` → `0`.
  - **Trajectory H07**: Clicking `E` (g3) changed `0` → `1`.
- **Application**: Always flip the clicked `g3` cell regardless of its original value.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the glyph's rule**:
   - **g1**: Flip the clicked cell.
   - **g2**: Flip the clicked cell and its left neighbor (if exists).
   - **g3**: Flip the clicked cell.
3. **Simulate the changes** using the original board state (before the click).
4. **Apply the changes** simultaneously to all affected cells.

---

## Unresolved Cases
- **Boundary Conditions for g2**: When a `g2` cell is on the leftmost column (no left neighbor), only the cell itself is flipped. This is consistent with all observed cases.
- **Neighbor Definitions**: The rule for `g2` assumes the left neighbor, but other neighbor interactions (e.g., right, up, down) are not observed in the training data. These remain unresolved.

---

## Example Prediction
**Scenario**: Clicking `D` (g3) on a board with state `101000101` (A=1, B=0, C=1, D=0, E=0, F=0, G=1, H=0, I=1).

- **Step 1**: Identify `D` as `g3`.
- **Step 2**: Apply `g3` rule: Flip `D` from `0` → `1`.
- **Result**: New state: `101100101`.

This prediction aligns with the inferred rules.