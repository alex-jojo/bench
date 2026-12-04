---
name: state-prediction-p08-h16
description: |
  Provisional Skill for Instance P08 with atomic toggle reuse
---

# Provisional Skill for Instance P08

## Glyph g1
**Observations:**
- Clicking a g1 cell toggles its value:
  - When the cell is **0** (e.g., button I in step 4 of trajectory H16), it becomes **1**.
  - When the cell is **1** (e.g., button E in step 5 of trajectory H16), it becomes **0**.

**Application:** [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle 0 ↔ 1]. No neighboring cells are affected.

## Glyph g2
**Observations:**
- Clicking a g2 cell that is **0** (e.g., button C in step 3 of trajectory H16) changes it to **1**.
- No instances in the trajectory show a g2 cell being **1** and clicked. Thus, the effect of clicking a **1** is **untested**.

**Application:** [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle 0 ↔ 1]. The behavior when clicking a **1** is **unknown** based on this data.

## Glyph g3
**Observations:**
- Clicking a g3 cell that is **1** (e.g., button H in step 1 or button A in step 2 of trajectory H16) changes it to **0**.
- No instances in the trajectory show a g3 cell being **0** and clicked. Thus, the effect of clicking a **0** is **untested**.

**Application:** [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle 0 ↔ 1]. The behavior when clicking a **0** is **unknown** based on this data.

## Notes on Uncertainty
- The rules for **g2** and **g3** are **partially defined**. Only the effect of clicking **0** for g2 and **1** for g3 is confirmed. Other cases remain **untested** in this trajectory.
- The observed transitions for g1 are **complete** (0 ⇄ 1), and no neighboring cells are affected in the provided data.
- All changes occur **simultaneously** using the original board state, with no chained effects triggered.
