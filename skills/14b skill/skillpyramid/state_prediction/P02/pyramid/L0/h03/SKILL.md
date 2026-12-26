---
name: state-prediction-p02-h03
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Glyph g1
**Rule**: When a `g1` cell is clicked:
- If the cell is **0**, flip **only itself**.
- If the cell is **1**, flip **itself and the cell directly below** (down neighbor).

**Evidence**:
- **Step 2**: Clicking `A` (g1, value 0) flipped only `A` (from 0→1).
- **Step 4**: Clicking `A` (g1, value 1) flipped `A` (1→0) and `D` (0→1).
- **Step 5**: Clicking `H` (g1, value 0) flipped only `H` (0→1).
- **Step 6**: Clicking `A` (g1, value 0) flipped only `A` (0→1).

**Unresolved**: No observations for `g1` clicked on 1 at board boundaries (e.g., bottom row). Rule assumes down neighbor is valid; boundary clipping may apply if no down neighbor exists.

---

## Glyph g2
**Rule**: When a `g2` cell is clicked:
- If the cell is **0**, flip **itself and the cell directly below** (down neighbor).
- If the cell is **1**, flip **only itself**.

**Evidence**:
- **Step 3**: Clicking `E` (g2, value 1) flipped only `E` (1→0).
- **Step 7**: Clicking `C` (g2, value 0) flipped `C` (0→1) and `F` (0→1).

**Unresolved**: No observations for `g2` clicked on 1 at board boundaries. Rule assumes down neighbor is valid; boundary clipping may apply if no down neighbor exists.

---

## Glyph g3
**Rule**: When a `g3` cell is clicked:
- If the cell is **1**, flip **only itself**.
- If the cell is **0**, **no effect** (untested).

**Evidence**:
- **Step 1**: Clicking `G` (g3, value 1) flipped only `G` (1→0).

**Unresolved**: No observations for `g3` clicked on 0. Cannot confirm behavior for 0-value cells.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's value** (0 or 1) before the click.
3. **Apply the rule**:
   - For **g1**:
     - Value 0: Flip self.
     - Value 1: Flip self and down neighbor (if exists).
   - For **g2**:
     - Value 0: Flip self and down neighbor (if exists).
     - Value 1: Flip self.
   - For **g3**:
     - Value 1: Flip self.
     - Value 0: No change (untested).
4. **Update the board** simultaneously using original values. Clip at boundaries if needed.

**Note**: Boundary clipping applies if a neighbor is out of bounds (e.g., clicking a bottom-row cell has no down neighbor). Unresolved cases (e.g., `g3` on 0) are assumed to have no effect unless further evidence is available.
