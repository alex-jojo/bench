---
name: state-prediction-p12-h12
description: |
  Skill for Instance P12 with atomic cell-flip reuse
---

### Skill for Instance P12

#### **Glyph g1**
- **Observations**: No recorded clicks on any g1 buttons (B, F, I) in the trajectory.
- **Inference**: The transition rules for g1 cannot be determined from the provided trajectory. Insufficient evidence to infer any rule.
- **Application**: Not applicable. Requires further data to define.

#### **Glyph g2**
- **Observations**:
  - **Step 2**: Clicked E (g2, value 0). Only the clicked cell (E) flipped from 0 to 1.
  - **Step 3**: Clicked E (g2, value 1). The clicked cell (E) flipped from 1 to 0. Neighbors B (up) and D (left) flipped from 1 to 0.
  - **Step 5**: Clicked A (g2, value 1). Only the clicked cell (A) flipped from 1 to 0 (no up or left neighbors to affect).
- **Inference**:
  - When a g2 cell is **0**, only the clicked cell flips.
  - When a g2 cell is **1**, the clicked cell flips, and its **up** and **left** neighbors (if they exist) also flip.
- **Application**:
  - [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell's value]
  - If the clicked g2 cell is 0, no neighbor updates occur.
  - If the clicked g2 cell is 1, flip the cell and its up and left neighbors (clip at board boundaries).

#### **Glyph g3**
- **Observations**:
  - **Step 1**: Clicked C (g3, value 0). Only the clicked cell (C) flipped from 0 to 1.
  - **Step 4**: Clicked G (g3, value 0). No changes occurred.
- **Inference**:
  - When a g3 cell is **0**, it flips **only itself** if the **down-right** neighbor exists (e.g., C has no down-right neighbor, so only itself flips). If the down-right neighbor is out of bounds (e.g., G), no changes occur.
  - No evidence for g3 when clicked on 1.
- **Application**:
  - [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell's value]
  - If the clicked g3 cell is 0, flip only the cell **and its down-right neighbor** if that neighbor exists. If the down-right neighbor is out of bounds, only the cell may flip (or none, as in step 4).

---

### **Unresolved Cases**
- **g1**: No data in the trajectory to infer rules.
- **g3 when clicked on 1**: No recorded clicks on g3 cells with value 1. Cannot determine behavior.
- **g2 when clicked on 1 with non-1 neighbors**: No examples where g2 neighbors are 0 when clicked on 1. Rule for neighbor flips is inferred from 1→0 transitions.
