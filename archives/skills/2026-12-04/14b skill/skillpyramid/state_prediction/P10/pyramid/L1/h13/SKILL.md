---
name: state-prediction-p10-h13
description: |
  Skill for Instance P10 with toggle-cell-value reuse
---

### Skill for Instance P10

---

#### **Glyph g3**  
**Observations**:  
- **Step 1**: Clicking **I (g3)** on value `1` flipped it to `0`.  
- **Step 3**: Clicking **A (g3)** on value `0` flipped it to `1`.  

**Rule**:  
When a cell with glyph **g3** is clicked, it **flips its own value** (0 → 1 or 1 → 0). This applies regardless of the original value.  

**Application**:  
- Clicking any g3 cell toggles its state via [reuse skill: toggle-cell-value | when: cell clicked | provides: self-value toggle].  
- No neighboring cells are affected.  

---

#### **Glyph g2**  
**Observations**:  
- **Step 2**: Clicking **F (g2)** on value `0` flipped it to `1`. No other changes.  
- **Step 4**: Clicking **G (g2)** on value `1` flipped **G** to `0` and its right neighbor **H** to `1`.  

**Rule**:  
When a cell with glyph **g2** is clicked:  
- If the cell’s value is **0**, it flips to **1** via [reuse skill: toggle-cell-value | when: cell clicked | provides: self-value toggle].  
- If the cell’s value is **1**, it flips **itself** (via [reuse skill: toggle-cell-value | when: cell clicked | provides: self-value toggle]) and its **right neighbor** (if within bounds).  

**Application**:  
- For a g2 cell:  
  - **On 0**: Use toggle-cell-value to flip only the clicked cell.  
  - **On 1**: Flip the clicked cell (via toggle-cell-value) and its right neighbor (e.g., G → H, but not I).  

---

#### **Glyph g1**  
**Observations**:  
- No clicks on g1 buttons (**B, D, H**) in the trajectory.  

**Rule**:  
**Unobserved**. The trajectory provides **no evidence** for g1’s behavior. Possible rules cannot be ruled out or confirmed.  

**Application**:  
- **Unknown**. Further data is required to determine how g1 affects the board.  

---

### Summary  
- **g3** and **g2** rules now delegate self-toggle to `toggle-cell-value`.  
- **g1** remains undetermined due to lack of observations.  
- Rules apply simultaneously using the original board state, clipping at boundaries.
