---
name: state-prediction-p03-h05
description: |
  Skill for Instance P03
---

### Skill for Instance P03

#### Glyph g1
**Evidence**:  
- In trajectory H05, clicking **H** (glyph g1, value 0) toggled **H** from 0 to 1, with no other changes.  
- No other g1 clicks were observed in the trajectory.  

**Rule**:  
Clicking a **g1** button toggles **itself** (regardless of its value).  

**Application**:  
- When a g1 button is clicked, flip its value (0 → 1 or 1 → 0).  
- No other cells are affected.  

---

#### Glyph g2
**Evidence**:  
- Clicking **F** (glyph g2, value 0) in step 3 toggled **F** from 0 to 1.  
- Clicking **A** (glyph g2, value 0) in step 5 toggled **C**, **D**, **E**, and **F** (from 1 → 0).  

**Uncertainty**:  
- The effect of clicking g2 depends on the **position** and **value** of the clicked cell, but the observed transitions are inconsistent.  
- No clear pattern emerges for how g2 affects other cells.  

**Rule**:  
Clicking a **g2** button toggles **itself**. If it is **0**, additional cells may be toggled depending on context, but this behavior is **not fully determined** by the available evidence.  

**Application**:  
- Always toggle the clicked g2 button.  
- **Do not assume** other cells are affected unless further evidence confirms it.  

---

#### Glyph g3
**Evidence**:  
- Clicking **G** (glyph g3, value 1) in step 1 toggled **G** from 1 to 0.  
- Clicking **D** (glyph g3, value 1) in step 2 toggled **D** from 1 to 0 and **E** from 1 to 0.  
- Clicking **D** (glyph g3, value 0) in step 4 toggled **D** from 0 to 1 and **F** from 0 to 1.  

**Rule**:  
Clicking a **g3** button toggles **itself**. If the clicked cell is **1**, it also toggles the cell to the **right** (same row, column +1). If the clicked cell is **0**, it toggles the cell **two columns to the right** (same row, column +2), if within bounds.  

**Application**:  
- Toggle the clicked g3 button.  
- If the button’s value is **1**, toggle the cell to the **right** (e.g., clicking **D** toggles **E**).  
- If the button’s value is **0**, toggle the cell **two columns to the right** (e.g., clicking **D** toggles **F**).  
- **Clip at board boundaries** (do not toggle cells outside the grid).  

---

### Summary of Uncertainty  
- **g1**: Confirmed rule (toggle itself).  
- **g2**: Insufficient evidence to determine secondary effects.  
- **g3**: Tentative rule based on value-dependent toggling of adjacent cells.  

**Note**: These rules are derived from the trajectory H05 and may require further validation on new boards.
