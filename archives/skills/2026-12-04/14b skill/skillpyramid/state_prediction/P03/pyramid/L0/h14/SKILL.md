---
name: state-prediction-p03-h14
description: |
  Provisional Skill for Instance P03
---

# Provisional Skill for Instance P03

## Glyph g1
**Rule**: Clicking a `g1` cell flips the cell itself and its **down** neighbor (if within bounds). This applies **regardless of the cell's state (0 or 1)**.

**Evidence**:
- **Step 4**: Clicking `B` (g1, state=1) flipped `B` (1→0) and its down neighbor `E` (0→1).
- **Step 5**: Clicking `B` (g1, state=0) flipped `B` (0→1) and its down neighbor `E` (1→0).

**Application**:
- To apply this rule, identify the clicked `g1` cell and its down neighbor. Flip both cells' states simultaneously.

---

## Glyph g2
**Rule**: Clicking a `g2` cell **when it is 1** flips the cell itself, its **left** neighbor (if within bounds), and its **up** neighbor (if within bounds). No evidence exists for when a `g2` cell is 0.

**Evidence**:
- **Step 1**: Clicking `F` (g2, state=1) flipped `F` (1→0), its left neighbor `E` (1→0), and its up neighbor `C` (0→1).
- **Step 2**: Clicking `A` (g2, state=1) flipped `A` (1→0) only (no left/up neighbors exist).

**Application**:
- To apply this rule, check if the clicked `g2` cell is 1. If so, flip the cell, its left neighbor (if present), and its up neighbor (if present).

---

## Glyph g3
**Observation**: No clicks on `g3` cells occurred in the provided trajectory. No evidence is available to infer transition rules for `g3`.

**Unresolved Cases**:
- The behavior of `g3` cells under any click condition remains unknown. This trajectory does not test `g3`, so no rule can be established.

---

## Summary
- **g1** and **g2** have rules supported by the trajectory.
- **g3** is untested in this instance. Alternative explanations for `g3` are not ruled out but require further observation.
