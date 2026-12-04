---
name: state-prediction-p08-h01
description: |
  Provisional Skill for Instance P08
---

# Provisional Skill for Instance P08

## Glyph g1
**Observations:**
- Clicking g1 toggles its value (0→1 or 1→0) without affecting neighboring cells.
- **Evidence:** 
  - Step 2: Clicking E (g1) changed E from 1→0.
  - Step 5: Clicking E (g1) changed E from 0→1.
  - Step 6: Clicking B (g1) changed B from 0→1.

**Application Procedure:** 
- Clicking any g1 cell: [reuse skill: toggle-cell-value | when: clicking any g1 cell | provides: toggle cell's value]

---

## Glyph g2
**Observations:**
- When a g2 cell is **1**, clicking it toggles it to **0** with no other changes.
- When a g2 cell is **0**, clicking it toggles it to **1** and also toggles the cell **below-left** (row+1, column-1) if it exists.
- **Evidence:**
  - Step 1: Clicking G (g2) changed G from 1→0 (no other changes).
  - Step 4: Clicking D (g2) changed D from 1→0 (no other changes).
  - Step 3: Clicking C (g2) changed C from 0→1 and toggled E (row+1, column-1) from 1→0.

**Application Procedure:**
- Click a g2 cell:
  - If its value is **1**, [reuse skill: toggle-cell-value | when: clicking g2 cell with value 1 | provides: toggle cell's value].
  - If its value is **0**, [reuse skill: toggle-cell-value | when: clicking g2 cell with value 0 | provides: toggle cell's value], then toggle the cell **below-left** (if within bounds).

---

## Glyph g3
**Observations:**
- No clicks on g3 (A, F, H) occurred in the trajectory.
- **Evidence:** 
  - No data to infer rules for g3.

**Application Procedure:**
- **Unresolved:** The transition rules for g3 are **unknown** based on this trajectory. Further observations are required to determine behavior.

---

### Notes
- The rules for g1 and g2 are supported by multiple observations, but **single examples do not confirm universal behavior** (e.g., g2's "below-left" rule is untested in other positions).
- **Untested possibilities:** g3's behavior, g2's behavior in edge cases (e.g., clicking column 1 or row 3), and whether g2's "below-left" rule applies to other g2 cells.
