---
name: state-prediction-p06-h14
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g1
**Rule**: When a cell with glyph `g1` is clicked:
- If the clicked cell was **1** before the click, **flip the clicked cell and its right neighbor** (if the neighbor exists within bounds). If the right neighbor is out of bounds, only the clicked cell is flipped.
- If the clicked cell was **0** (not observed in this trajectory), the rule is unknown.

**Evidence**:
- **Step 1**: Clicking `I` (g1, value 1) flipped only `I` (since it's at column 3, no right neighbor).
- **Step 2**: Clicking `G` (g1, value 1) flipped `G` and its right neighbor `H`.

## Glyph g3
**Rule**: When a cell with glyph `g3` is clicked:
- If the clicked cell was **0** before the click, **flip only the clicked cell**.
- If the clicked cell was **1** (not observed in this trajectory), the rule is unknown.

**Evidence**:
- **Step 3**: Clicking `B` (g3, value 0) flipped only `B`.
- **Step 4**: Clicking `F` (g3, value 0) flipped only `F`.

## Glyph g2
**Rule**: No data is available in the provided trajectory to determine the transition rules for `g2`. Further observations are required.

**Unresolved Cases**:
- The behavior of `g2` when clicked on 0 or 1 is not observed in this trajectory. Alternative explanations cannot be ruled out without additional data.

---

### Application Procedure
- For a new board, apply the rules for `g1` and `g3` as described. For `g2`, avoid making assumptions and consult additional data if necessary. Always apply changes simultaneously using the original board state, clipping at boundaries.
