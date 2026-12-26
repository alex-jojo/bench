---
name: state-prediction-p05-h16
description: |
  Skill for Instance P05
---

### Skill for Instance P05

This skill identifies the state-transition rules for the glyphs **g1**, **g2**, and **g3** based on the observed trajectory H16. Each rule specifies how clicking a cell affects itself and its neighbors, depending on the cell's original value (0 or 1). The rules are derived from the observed changes in the board state after each click.

---

#### **Glyph g1**
- **Observed behavior**: Clicking a **g1** cell with value **0** flips the clicked cell to **1**. No other cells change.
- **Evidence**: Trajectory H16, step 4 (clicking H, which is **g1** with value 0).
- **Rule**: When a **g1** cell is clicked:
  - If the cell is **0**, flip the clicked cell to **1**.
  - **Uncertainty**: No evidence exists for **g1** when clicked on **1**. The rule for **g1** on **1** remains undetermined.

---

#### **Glyph g2**
- **Observed behavior**:
  - When a **g2** cell is clicked on **0**, it flips to **1**. No other cells change.
  - When a **g2** cell is clicked on **1**, it flips to **0**, and its **right neighbor** is also flipped.
- **Evidence**:
  - Trajectory H16, step 2 (clicking **C**, **g2** with value 1): flipped **C** and **F** (right neighbor).
  - Trajectory H16, step 3 (clicking **A**, **g2** with value 0): only **A** flipped.
- **Rule**: When a **g2** cell is clicked:
  - If the cell is **0**, flip the clicked cell.
  - If the cell is **1**, flip the clicked cell and its **right neighbor**.
  - **Neighbor Table** for **g2** when clicked on **1**:
    - (1, 0) → 1 (flip neighbor from 0 to 1)
    - (1, 1) → 0 (flip neighbor from 1 to 0)

---

#### **Glyph g3**
- **Observed behavior**:
  - When a **g3** cell is clicked on **0**, it flips to **1**, and its **right neighbor** is flipped.
  - When a **g3** cell is clicked on **1**, it flips to **0**, and its **right neighbor** and the **right neighbor of the right neighbor** are also flipped.
- **Evidence**:
  - Trajectory H16, step 1 (clicking **E**, **g3** with value 0): flipped **E** and **F** (right neighbor).
  - Trajectory H16, step 5 (clicking **D**, **g3** with value 1): flipped **D**, **E**, and **F** (right neighbor and right of right neighbor).
- **Rule**: When a **g3** cell is clicked:
  - If the cell is **0**, flip the clicked cell and its **right neighbor**.
  - If the cell is **1**, flip the clicked cell, its **right neighbor**, and the **right neighbor of the right neighbor**.
  - **Neighbor Table** for **g3**:
    - **Clicked on 0**:
      - (0, 0) → 0 (no change)
      - (0, 1) → 0 (flip neighbor from 1 to 0)
    - **Clicked on 1**:
      - (1, 0) → 1 (flip neighbor from 0 to 1)
      - (1, 1) → 0 (flip neighbor from 1 to 0)

---

### Application Procedure
To predict the board after a click:
1. Identify the clicked cell's glyph and its original value (0 or 1).
2. Apply the corresponding rule for that glyph:
   - **g1**: Flip the clicked cell if it was 0.
   - **g2**: Flip the clicked cell and its right neighbor if it was 1; flip only the clicked cell if it was 0.
   - **g3**: Flip the clicked cell and its right neighbor if it was 0; flip the clicked cell, right neighbor, and right of right neighbor if it was 1.
3. Use the original board values to compute neighbor updates simultaneously (no chained effects).
4. Clip updates at board boundaries (e.g., no left neighbor for column 1).

---

### Notes on Uncertainty
- **g1** has no observed data for clicks on **1**; its rule for that case is unknown.
- **g3**'s rule for **1** is inferred from limited evidence (one example). Additional data would be needed to confirm the "right of right neighbor" behavior.
