---
name: state-prediction-p12-h17
description: |
  Skill for Instance P12 with atomic cell-flip reuse
---

### Skill for Instance P12

---

#### **Glyph g1 Rules**
- **When clicked on a 0**: [reuse skill: cell-value-flip | when: cell is clicked | provides: flip cell value]
  - *Evidence*: Trajectory H17, step 1 (click B, initial value 0 → 1).
- **When clicked on a 1**: [reuse skill: cell-value-flip | when: cell is clicked | provides: flip cell value], then flip **right** neighbor and **down** neighbor (if exist).
  - *Evidence*: Trajectory H17, step 4 (click B, initial value 1 → 0; C and E also flipped from 0 to 1).

**Application**: For any cell with glyph g1:
- If the cell is 0: [reuse skill: cell-value-flip | when: cell is clicked | provides: flip cell value]
- If the cell is 1: [reuse skill: cell-value-flip | when: cell is clicked | provides: flip cell value], then flip right neighbor (if exists) and down neighbor (if exists).

---

#### **Glyph g2 Rules**
- **When clicked on a 1**: [reuse skill: cell-value-flip | when: cell is clicked | provides: flip cell value], then flip **up** neighbor (if exists).
  - *Evidence*: Trajectory H17, step 2 (click D, initial value 1 → 0; A also flipped from 1 to 0).

**Unresolved**: No observations for g2 clicked on 0. Cannot determine its behavior in this case.

**Application**: For any cell with glyph g2:
- If the cell is 1: [reuse skill: cell-value-flip | when: cell is clicked | provides: flip cell value], then flip up neighbor (if exists).
- If the cell is 0: Unknown; not tested.

---

#### **Glyph g3 Rules**
- **When clicked on a 0**: [reuse skill: cell-value-flip | when: cell is clicked | provides: flip cell value]
  - *Evidence*: Trajectory H17, step 3 (click H, initial value 0 → 1).

**Unresolved**: No observations for g3 clicked on 1. Cannot determine its behavior in this case.

**Application**: For any cell with glyph g3:
- If the cell is 0: [reuse skill: cell-value-flip | when: cell is clicked | provides: flip cell value]
- If the cell is 1: Unknown; not tested.

---

### Summary of Applicability
- **g1**: Fully defined for both 0 and 1.
- **g2**: Defined only for 1; 0 is untested.
- **g3**: Defined only for 0; 1 is untested.

**Uncertainty**: Rules for g2 and g3 when clicked on 0 or 1 (respectively) are not confirmed. All claims are grounded in the provided trajectory data.
