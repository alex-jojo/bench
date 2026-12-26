---
name: state-prediction-p08-h08
description: |
  Skill for Instance P08
---

### Skill for Instance P08

#### Glyph g1
- **Observations**: Clicking **E** (g1, value 0) in step 3 flipped only **E** from 0 to 1. No evidence for g1 clicked when value is 1.
- **Rule**: When a g1 cell is clicked and its value is **0**, it flips to **1**. No observed behavior when value is **1**.
- **Application**: If a g1 cell is clicked and is **0**, flip it to **1**. If it is **1**, the effect is **unknown** (no evidence provided).

#### Glyph g2
- **Observations**: Clicking **C** (g2, value 0) in step 1 and **G** (g2, value 0) in step 5 flipped only themselves to **1**. No evidence for g2 clicked when value is 1.
- **Rule**: When a g2 cell is clicked and its value is **0**, it flips to **1**. No observed behavior when value is **1**.
- **Application**: If a g2 cell is clicked and is **0**, flip it to **1**. If it is **1**, the effect is **unknown** (no evidence provided).

#### Glyph g3
- **Observations**:
  - Clicking **F** (g3, value 0) in step 2 flipped only **F** to **1**.
  - Clicking **H** (g3, value 1) in step 4 flipped **H** and **I** (right neighbor) to **0**.
  - Clicking **A** (g3, value 1) in step 6 flipped **A** and **B** (right neighbor) to **0**.
- **Rule**: When a g3 cell is clicked:
  - If its value is **0**, flip it to **1**.
  - If its value is **1**, flip it to **0** and also flip its **right neighbor** (if within bounds) to **1 - original value**.
- **Application**: Clicking a g3 cell toggles its value. If it was **1**, also toggle its **right neighbor** (e.g., **B** for **A**, **I** for **H**). If the right neighbor is out of bounds, only the cell itself is flipped.

---

### Notes
- The rules for **g1** and **g2** are **incomplete** due to lack of evidence for when the clicked cell is **1**.
- The rule for **g3** is **fully supported** by the observed transitions, including boundary handling (e.g., no right neighbor for **I**).
