---
name: state-prediction-p08-h18
description: |
  Skill for Instance P08
---

### Skill for Instance P08

#### Glyph g1
**Rule**:  
When a **g1** cell is clicked:  
- [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value (0 ↔ 1)]  
- If the cell was **0** before the click, flip the cell **directly below** (if within bounds).  
- If the cell was **1** before the click, flip the cell **directly above** (if within bounds).  

**Supporting Evidence**:  
- **Step 3**: Clicking **E (g1, 0)** flipped **E** (0→1) and **H** (0→1) (cell below E).  
- **Step 6**: Clicking **B (g1, 1)** flipped **B** (1→0) (no cell above B).  
- **Step 4**: Clicking **I (g1, 0)** flipped **I** (0→1) (no cell below I).  

**Unresolved Cases**:  
No observations for **g1** when the clicked cell is **1** and has a cell above (e.g., clicking **E** when it is 1).  

---

#### Glyph g2
**Rule**:  
When a **g2** cell is clicked:  
- [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value (0 ↔ 1)]  
- If the cell was **1** before the click, no additional changes.  
- If the cell was **0** before the click, the effect is **untested**.  

**Supporting Evidence**:  
- **Step 1**: Clicking **D (g2, 1)** flipped **D** (1→0).  

**Unresolved Cases**:  
No observations for **g2** when the clicked cell is **0**.  

---

#### Glyph g3
**Rule**:  
When a **g3** cell is clicked:  
- [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value (0 ↔ 1)]  
- If the cell was **1** before the click, flip the cell **immediately to the right** (if within bounds).  
- If the cell was **0** before the click, no additional changes.  

**Supporting Evidence**:  
- **Step 2**: Clicking **F (g3, 1)** flipped **F** (1→0) (no cell to the right).  
- **Step 5**: Clicking **H (g3, 1)** flipped **H** (1→0) and **I** (1→0) (cell to the right).  
- **Step 7**: Clicking **A (g3, 0)** flipped **A** (0→1).  

**Unresolved Cases**:  
No observations for **g3** when the clicked cell is **0** and has a cell to the right (e.g., clicking **B** or **C** when they are 0).  

---

### Application Procedure  
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Check the cell’s state (0 or 1) **before** the click.  
3. [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value (0 ↔ 1)]  
4. Apply glyph-specific neighbor rules based on the original board state and pre-click value.  
5. Clip changes at board boundaries (e.g., no left neighbor for column 1, no right neighbor for column 3).  
6. Apply all changes simultaneously.  

**Example**:  
If a **g3** cell in column 2 is clicked and is **1**, [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle cell's value (0 ↔ 1)] and flip the cell in column 3 (if exists).
