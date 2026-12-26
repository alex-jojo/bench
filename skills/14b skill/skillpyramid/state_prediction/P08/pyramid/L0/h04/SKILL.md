---
name: state-prediction-p08-h04
description: |
  Skill for Instance P08
---

### Skill for Instance P08

#### **Glyph g1**
- **Observations**: Clicking button I (g1) in state `110100000` (I=0) results in `110100001` (I=1). Only the clicked cell changes.
- **Rule**: When a g1 cell is clicked, it flips its own value (0→1 or 1→0). No neighbors are affected.
- **Evidence**: Trajectory H04, step 3 (click I). No neighbor changes observed.
- **Uncertainty**: No evidence of neighbor effects; rule applies only to self-flip.

#### **Glyph g2**
- **Observations**: Clicking C (g2) in state `111100011` (C=1) results in `110100011` (C=0). Clicking G (g2) in state `000100001` (G=0) results in `000100101` (G=1). Only the clicked cell changes in both cases.
- **Rule**: When a g2 cell is clicked, it flips its own value (0→1 or 1→0). No neighbors are affected.
- **Evidence**: Trajectory H04, steps 1 (click C) and 5 (click G). No neighbor changes observed.
- **Uncertainty**: No evidence of neighbor effects; rule applies only to self-flip.

#### **Glyph g3**
- **Observations**: Clicking H (g3) in state `110100011` (H=1) results in `110100000` (H=0). Clicking A (g3) in state `000100001` (A=1) results in `000100001` (A=0). Only the clicked cell changes in both cases.
- **Rule**: When a g3 cell is clicked, it flips its own value (0→1 or 1→0). No neighbors are affected.
- **Evidence**: Trajectory H04, steps 2 (click H) and 4 (click A). No neighbor changes observed.
- **Uncertainty**: No evidence of neighbor effects; rule applies only to self-flip.

---

### **Application Procedure**
- **Step 1**: Identify the glyph of the clicked button using the layout.
- **Step 2**: Flip the value of the clicked cell (0→1 or 1→0).
- **Step 3**: Apply the change to the board simultaneously, using the original state for all calculations.
- **Step 4**: Do not modify any other cells (no neighbor effects observed in this instance).

**Note**: The observed behavior for all glyphs is strictly self-flip. No neighbor interactions were detected in the provided trajectory. This skill is derived from the evidence in trajectory H04. Unresolved cases (e.g., neighbor effects) remain untested due to insufficient data.
