---
name: state-prediction-p04-h19
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### Glyph g1
**Observed Rule:**  
When a **g1** button is clicked **on a 1**, it flips **only itself**.  
**Evidence:**  
- In the final step of trajectory H19, clicking **I (g1)** (which was 1) changed it to 0. No other cells were affected.  
**Uncertainty:**  
- No data on **g1** clicked on 0. The rule for 0 is untested.

#### Glyph g2
**Observed Rule:**  
When a **g2** button is clicked **on a 1**, it flips **itself, its left, and right neighbors**.  
**Evidence:**  
- In trajectory H19, clicking **B (g2)** (which was 1) flipped **A (left), B (self), and C (right)** from 1→0, 1→0, and 1→0 respectively.  
**Uncertainty:**  
- No data on **g2** clicked on 0. The rule for 0 is untested.

#### Glyph g3
**Observed Rule:**  
When a **g3** button is clicked **on a 0**, it flips **itself and its left neighbor**.  
**Evidence:**  
- In trajectory H19:  
  - Clicking **C (g3)** (0) flipped **B (left) and C (self)** from 0→1, 0→1.  
  - Clicking **E (g3)** (0) flipped **D (left) and E (self)** from 0→1, 0→1.  
**Uncertainty:**  
- No data on **g3** clicked on 1. The rule for 1 is untested.

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. **Apply the corresponding rule**:  
   - **g1 (1 → 0)**: Flip only the clicked cell.  
   - **g2 (1 → 0)**: Flip the clicked cell and its left/right neighbors.  
   - **g3 (0 → 1)**: Flip the clicked cell and its left neighbor.  
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1).  
5. **Update all cells simultaneously** using the original board state.  

**Note:** Rules for untested cases (e.g., g1 on 0, g2 on 0, g3 on 1) are unknown and should not be assumed.
