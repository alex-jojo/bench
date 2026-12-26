---
name: state-prediction-p12-h03
description: |
  Skill for Instance P12 with atomic cell-flip reuse
---

### Skill for Instance P12

#### **Glyph g1**
- **Effect:** [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]. No neighbors are affected.
- **Supporting Evidence:**
  - **Trajectory H03, Step 2:** Clicking F (g1=1) flipped F from 1→0. No other cells changed.
  - **Trajectory H03, Step 5:** Clicking F (g1=0) flipped F from 0→1. No other cells changed.
- **Application:** Clicking any g1 cell triggers the atomic cell-flip operation, toggling its state independently of neighbors.

#### **Glyph g2**
- **Effect:** [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]. If the clicked cell was **1**, the **down neighbor** (if exists) is flipped. If the clicked cell was **0**, the **up neighbor** (if exists) is flipped.
- **Supporting Evidence:**
  - **Trajectory H03, Step 3:** Clicking E (g2=1) flipped E from 1→0 and down neighbor H from 0→1.
  - **Trajectory H03, Step 6:** Clicking E (g2=0) flipped E from 0→1 and up neighbor B from 0→1.
  - **Trajectory H03, Step 4:** Clicking A (g2=1) flipped A from 1→0. No down neighbor (D=1) was flipped, as its value was 1 (no flip).
- **Application:** When clicking a g2 cell, the atomic cell-flip operation is triggered first. Subsequent neighbor effects depend on the pre-click value and position (up/down neighbors). Boundary checks apply.

#### **Glyph g3**
- **Effect:** [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value]. No neighbors are affected.
- **Supporting Evidence:**
  - **Trajectory H03, Step 1:** Clicking H (g3=0) flipped H from 0→1. No other cells changed.
- **Application:** Clicking any g3 cell triggers the atomic cell-flip operation, toggling its state independently of neighbors.

#### **Unresolved Cases**
- **g2 Neighbor Behavior:** The rule for g2 assumes directional neighbor effects (down for 1, up for 0), but this was not tested for left/right neighbors. For example, clicking E (g2=1) did not affect right neighbor F (0→0), though the rule might imply flipping all neighbors under certain conditions. Further data would clarify this.
- **g3 Behavior on 1:** Only one instance of g3 (H=0) was clicked. No evidence exists for clicking a g3 cell with value 1.

---

### Summary
Use the atomic cell-flip operation for all glyph interactions. For g1 and g3, only the clicked cell toggles. For g2, the atomic flip is applied first, followed by glyph-specific neighbor rules based on pre-click value and position. Boundary checks ensure no out-of-bounds modifications.
