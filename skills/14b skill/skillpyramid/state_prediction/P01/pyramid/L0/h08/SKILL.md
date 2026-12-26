---
name: state-prediction-p01-h08
description: |
  Skill for Instance P01
---

### Skill for Instance P01

#### Glyph g1
**Evidence:**
- Trajectory H08, step 3: Clicking I (g1) when it was 1 flipped only I (from 1 to 0). No other cells changed.
- No observed clicks on g1 when it was 0.

**Rule:**
- When a g1 cell is clicked and its original value is **1**, it flips to **0**. No neighboring cells are affected.
- **Uncertainty:** No evidence for g1 behavior when clicked on 0.

#### Glyph g2
**Evidence:**
- Trajectory H08, step 1: Clicking E (g2) when it was 0 flipped only E (from 0 to 1). No neighbors changed.
- Trajectory H08, step 2: Clicking E (g2) when it was 1 flipped E (from 1 to 0) and its **left (D)** and **right (F)** neighbors (from 1 to 0).

**Rule:**
- When a g2 cell is clicked and its original value is **0**, it flips to **1**. No neighbors are affected.
- When a g2 cell is clicked and its original value is **1**, it flips to **0**, and its **left and right** neighbors also flip.

#### Glyph g3
**Evidence:**
- Trajectory H08, step 5: Clicking C (g3) when it was 0 flipped only C (from 0 to 1). No neighbors changed.
- Trajectory H08, step 6: Clicking C (g3) when it was 1 flipped C (from 1 to 0) and its **left neighbor (B)** (from 0 to 1).
- Trajectory H08, step 4: Clicking D (g3) when it was 0 had **no effect**, contradicting the rule derived from step 5.

**Rule:**
- When a g3 cell is clicked and its original value is **0**, it flips to **1**. No neighbors are affected.
- When a g3 cell is clicked and its original value is **1**, it flips to **0**, and its **left** neighbor flips.
- **Uncertainty:** Step 4 (clicking D, g3, 0 → no change) conflicts with step 5 (clicking C, g3, 0 → flip). This discrepancy may indicate a boundary condition or data inconsistency.

#### Application Procedure
- **g1:** Clicking a g1 cell when it is 1 flips it to 0. No neighbors are affected.
- **g2:** Clicking a g2 cell:
  - If it was 0: Flip only the cell.
  - If it was 1: Flip the cell and its left/right neighbors.
- **g3:** Clicking a g3 cell:
  - If it was 0: Flip only the cell.
  - If it was 1: Flip the cell and its left neighbor.
- **Boundary Handling:** Changes are clipped at board boundaries (no out-of-bounds cells). Neighbors are only affected if they exist.
