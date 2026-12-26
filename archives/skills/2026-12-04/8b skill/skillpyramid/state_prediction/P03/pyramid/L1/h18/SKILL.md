---
name: state-prediction-p03-h18
description: |
  Applies glyph-specific cell toggling rules using the shared toggle-cell-value operation
---

### Skill Output

#### **Glyph Transition Rules**

**g1**:  
- **Rule**: Clicking a g1 cell with value **1** toggles itself and the cell to the **right**. If the cell is on the right edge (no right neighbor), only itself is toggled.  
- **Evidence**: Clicking **H** (g1, 1) in the third step toggled **H** and **I** (right neighbor).  
- **Uncertainty**: No data exists for clicking a g1 cell with value **0**.  

**g2**:  
- **Rule**: Clicking a g2 cell with value **1** toggles itself and the cell to the **left**. If the cell is on the left edge (no left neighbor), only itself is toggled.  
- **Evidence**: Clicking **C** (g2, 1) in the fourth step toggled **C** and **B** (left neighbor).  
- **Uncertainty**: No data exists for clicking a g2 cell with value **0**.  

**g3**:  
- **Rule**: Clicking a g3 cell toggles itself **regardless of its value (0 or 1)**. No other cells are affected.  
- **Evidence**: Clicking **D** (g3, 1) toggled **D** to 0; clicking **G** (g3, 0) toggled **G** to 1.  
- **Uncertainty**: No edge cases (e.g., boundary cells) are tested for g3.  

---

#### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** before clicking (0 or 1).  
3. **Toggle the cell's value** using [reuse skill: toggle-cell-value | when: cell clicked | provides: value toggle].  
4. **Apply neighbor toggles conditionally**:  
   - For **g1**: If original value was **1**, toggle the cell to the **right** (if exists).  
   - For **g2**: If original value was **1**, toggle the cell to the **left** (if exists).  
   - For **g3**: No neighbor effects.  
5. **Simultaneously update** all affected cells using the **original board state**.  

---

#### **Unresolved Cases**  
- **g1/g2 with 0 value**: No observed transitions; rules for these cases remain untested.  
- **Boundary interactions**: Rules for edge cells (e.g., leftmost/rightmost) are inferred but not explicitly validated.
