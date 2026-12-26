---
name: state-prediction-p02-h19
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Glyph g1
**Rule**: When a cell with glyph `g1` is clicked and its value is `1`, it flips itself and the cell directly below it (if within bounds). If the clicked cell is `0`, the rule is **not observed** in this trajectory.

**Supporting Evidence**:
- **Step 1 (H19)**: Clicking `A` (g1, value `1`) flipped `A` (from `1` to `0`) and `D` (from `0` to `1`). `D` is directly below `A`.
- **Step 2 (H19)**: Clicking `H` (g1, value `1`) flipped `H` (from `1` to `0`). No cell below `H` exists, so only `H` changed.

**Application**: For any `g1` cell, if its value is `1`, flip itself and the cell below (if within bounds). If the value is `0`, the effect is **unknown** from this data.

---

## Glyph g2
**Rule**: **No observed transitions** for `g2` in this trajectory. No `g2` cell was clicked, so its rules cannot be determined from the provided data.

**Supporting Evidence**:
- No actions in the trajectory involved clicking `g2` cells (`D`, `E`, `F`). Changes to `g2` cells (e.g., `D` in Step 1) were caused by `g1` clicks, not by `g2` rules.

**Application**: Cannot infer transition rules for `g2` from this trajectory. Further observations are required.

---

## Glyph g3
**Rule**: When a cell with glyph `g3` is clicked and its value is `0`, it flips itself. If the value is `1`, the effect is **not observed** in this trajectory.

**Supporting Evidence**:
- **Step 3 (H19)**: Clicking `I` (g3, value `0`) flipped `I` (from `0` to `1`).
- **Step 4 (H19)**: Clicking `B` (g3, value `0`) flipped `B` (from `0` to `1`).

**Application**: For any `g3` cell, if its value is `0`, flip itself. If the value is `1`, the effect is **unknown** from this data.

---

## Summary
- **g1**: Flips itself and the cell below (if exists) when clicked on `1`.
- **g2**: No data; rules unknown.
- **g3**: Flips itself when clicked on `0`.  
**Unresolved Cases**: Effects of `g1` on `0`, `g2` in all cases, and `g3` on `1` remain undetermined.
