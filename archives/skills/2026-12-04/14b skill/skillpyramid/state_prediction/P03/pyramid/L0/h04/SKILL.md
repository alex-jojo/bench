---
name: state-prediction-p03-h04
description: |
  Skill for Instance P03
---

### Skill for Instance P03

#### Glyph g1
**Observations:**
- **Clicking g1 when it is 0:**  
  In step 2 of trajectory H04, clicking **B** (g1, 0) toggled **B** to 1. No other cells changed.  
  **Evidence:** `000111111` → `110111111` after clicking B (0 → 1).  

- **Clicking g1 when it is 1:**  
  In step 3 of H04, clicking **B** (g1, 1) toggled **B** to 0 and **E** (directly below) to 0.  
  In the terminal step of H04, clicking **H** (g1, 1) toggled **H** to 0 and **I** (to the right) to 0.  
  **Evidence:**  
  - `110111111` → `101101111` after clicking B (1 → 0, E 1 → 0).  
  - `001111111` → `001111100` after clicking H (1 → 0, I 1 → 0).  

**Rule:**  
When a **g1** cell is clicked:  
- If it is **0**, toggle **only itself**.  
- If it is **1**, toggle **itself** and the **cell directly below** (if within bounds) or the **cell to the right** (if at the bottom row).  

**Uncertainty:**  
The rule for g1 when clicked on 1 is **partially supported** by the trajectory but **not fully confirmed** due to conflicting neighbor effects (E vs. I). Further data is needed to generalize.

---

#### Glyph g2
**Observations:**
- **Clicking g2 when it is 0:**  
  In step 1 of H04, clicking **A** (g2, 0) toggled **A** to 1. No other cells changed.  
  **Evidence:** `000111111` → `100111111`.  

- **Clicking g2 when it is 1:**  
  In step 4 of H04, clicking **A** (g2, 1) toggled **A** to 0. No other cells changed.  
  **Evidence:** `101101111` → `001101111`.  

**Rule:**  
When a **g2** cell is clicked, **toggle itself only**, regardless of its initial state (0 or 1).  

**Uncertainty:**  
No evidence of neighbor effects for g2. The rule is **fully supported** by the trajectory.

---

#### Glyph g3
**Observations:**
- **Clicking g3 when it is 0:**  
  In step 5 of H04, clicking **E** (g3, 0) toggled **E** to 1. No other cells changed.  
  **Evidence:** `001101111` → `001111111`.  

- **Clicking g3 when it is 1:**  
  No such instance exists in the trajectory.  

**Rule:**  
When a **g3** cell is clicked:  
- If it is **0**, toggle **only itself**.  
- If it is **1**, **unknown** (no evidence in the trajectory).  

**Uncertainty:**  
The rule for g3 when clicked on 1 is **untested**. No data is available to infer its behavior.

---

### Application Procedure
To apply these rules to a new board:  
1. **Identify the glyph** of the clicked cell.  
2. **Check its state (0 or 1)** before the click.  
3. **Apply the corresponding rule** for that glyph:  
   - **g1**: Toggle itself and possibly a neighbor (below or right) if it is 1.  
   - **g2**: Toggle itself only.  
   - **g3**: Toggle itself only if it is 0.  
4. **Clip changes at board boundaries** and apply all updates simultaneously using the original board state.  

**Note:** For g1 and g3, further data is needed to confirm neighbor rules.
