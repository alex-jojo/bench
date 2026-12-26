---
name: state-prediction-p04-h18
description: |
  Skill for Instance P04
---

# Skill for Instance P04

## Glyph g1 (Buttons D, G, I)
**Rule**: Clicking a g1 cell toggles its value (0 ↔ 1) **only itself**, regardless of its current state. No adjacent cells are affected.

**Evidence**:
- **Step 3**: Clicking G (g1, value=1) toggled G from 1 → 0.
- **Step 5**: Clicking D (g1, value=0) toggled D from 0 → 1.

**Application**:
- When clicking a g1 cell, flip its value. No other cells change.

---

## Glyph g2 (Buttons B, F, H)
**Rule**: Clicking a g2 cell toggles its value **and the cell to its right** if the cell exists. This applies **only when the clicked cell is 0**. If the cell is 1, the behavior is untested.

**Evidence**:
- **Step 2**: Clicking H (g2, value=0) toggled H (0 → 1) and I (1 → 0).

**Unresolved**:
- No observations of clicking g2 on a 1. The rule for g2 on 1 is unknown.

**Application**:
- If the clicked g2 cell is 0, toggle itself and the cell to the right (if within bounds). If the cell is 1, behavior is undefined by this data.

---

## Glyph g3 (Buttons A, C, E)
**Rule**: Clicking a g3 cell toggles its value **and the cell to its left** if the cell exists. This applies **only when the clicked cell is 0**. If the clicked cell is 1, only itself is toggled.

**Evidence**:
- **Step 1**: Clicking E (g3, value=0) toggled E (0 → 1) and D (1 → 0).
- **Step 4**: Clicking A (g3, value=1) toggled A (1 → 0), with no other changes (no cell to the left of A).

**Application**:
- If the clicked g3 cell is 0, toggle itself and the cell to the left (if within bounds).
- If the clicked g3 cell is 1, toggle only itself.

---

## Summary of Unresolved Cases
- **g2 on 1**: No observed data; behavior is unknown.
- **g3 on 1**: Confirmed to toggle only itself.
- **g1 on any value**: Confirmed to toggle only itself.
