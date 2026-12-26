---
name: state-prediction-p03-h04
description: |
  Skill for Instance P03
---

### Skill for Instance P03

#### **Glyph g1**
**Evidence:**
- Clicking **g1** on **0** flips only the clicked cell (e.g., step 2: B from 0→1).
- Clicking **g1** on **1** flips the clicked cell, the cell to the **right**, and the cell **below** (e.g., step 3: B from 1→0, C from 0→1, E from 1→0; step 6: H from 1→0, I from 1→0).

**Rule:**  
When a **g1** button is clicked:
- If the clicked cell is **0**, flip only the clicked cell.
- If the clicked cell is **1**, flip the clicked cell, the cell to the **right**, and the cell **below** (clipping at board boundaries).

#### **Glyph g2**
**Evidence:**
- Clicking **g2** on **0** flips only the clicked cell (e.g., step 1: A from 0→1).
- Clicking **g2** on **1** flips only the clicked cell (e.g., step 4: A from 1→0).

**Rule:**  
When a **g2** button is clicked:
- Flip only the clicked cell, regardless of its value (0 or 1).

#### **Glyph g3**
**Evidence:**
- Clicking **g3** on **0** flips only the clicked cell (e.g., step 5: E from 0→1).
- No observations of **g3** being clicked on **1**.

**Rule:**  
When a **g3** button is clicked:
- If the clicked cell is **0**, flip only the clicked cell.
- If the clicked cell is **1**, the effect is **uncertain** due to insufficient evidence. Assume it may flip the clicked cell, but this requires further testing.

---

### Application Procedure
1. **Identify the clicked cell's glyph and its pre-click value (0 or 1).**
2. **Apply the corresponding rule:**
   - **g1**: Flip the clicked cell and its right/below neighbors (if they exist) when the clicked cell is **1**.
   - **g2**: Flip only the clicked cell, regardless of its value.
   - **g3**: Flip only the clicked cell if it is **0**; behavior for **1** is uncertain.
3. **Update the board simultaneously using the original values.**
4. **Clip changes at board boundaries (e.g., no cell below row 3 or right of column 3).**

---

### Notes on Uncertainty
- **g3** lacks data for clicks on **1**. The rule for **g3** is only partially confirmed.
- All rules apply independently of the goal and remaining clicks.
