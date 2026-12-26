---
name: state-prediction-p01-h04
description: |
  Skill for Instance P01
---

### Skill for Instance P01

#### Glyph g1
- **Rule**: Clicking a `g1` cell flips the clicked cell only. No neighbors are affected.
- **Evidence**: 
  - Clicking **I** (g1, value 0) flipped it to 1 (Trajectory H04, step 2).
  - Clicking **H** (g1, value 1) flipped it to 0 (Trajectory H04, step 3).
- **Application**: When a `g1` cell is clicked, its value toggles (0→1 or 1→0). Neighboring cells remain unchanged.

#### Glyph g2
- **Rule**: Clicking a `g2` cell flips the clicked cell and the **right neighbor**. The right neighbor is flipped if the clicked cell’s original value is 1; otherwise, it remains unchanged.
- **Evidence**: 
  - Clicking **G** (g2, value 1) flipped it to 0 and its right neighbor **H** (value 0) to 1 (Trajectory H04, step 1).
- **Application**: When a `g2` cell is clicked, the clicked cell toggles. If the clicked cell was 1, its right neighbor also toggles. If the right neighbor is out-of-bounds, it is ignored.

#### Glyph g3
- **Rule**: Clicking a `g3` cell flips the clicked cell only. No neighbors are affected.
- **Evidence**: 
  - Clicking **D** (g3, value 0) flipped it to 1 (Trajectory H04, step 4).
  - Clicking **C** (g3, value 0) flipped it to 1 (Trajectory H04, step 5).
- **Application**: When a `g3` cell is clicked, its value toggles. Neighboring cells remain unchanged.

#### Unresolved Cases
- **g2 with clicked value 0**: No observed case where a `g2` cell was clicked with a 0 value. The rule for `g2` assumes the right neighbor is flipped only if the clicked value is 1, but this remains untested.
- **g1/g3 with neighbor effects**: No evidence suggests `g1` or `g3` affect neighbors. These rules are inferred from the lack of observed neighbor changes during clicks. Alternative explanations (e.g., conditional neighbor effects) cannot be ruled out without further data.
