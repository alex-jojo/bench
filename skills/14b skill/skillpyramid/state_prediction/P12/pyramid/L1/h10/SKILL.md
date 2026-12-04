---
name: state-prediction-p12-h10
description: |
  Provisional Skill for Instance P12
---

### Provisional Skill for Instance P12

This skill infers the state-transition rules for glyphs **g1**, **g2**, and **g3** based on the trajectory **H10**. Each rule is derived from observed changes in the board state during clicks. Unresolved cases are noted where evidence is insufficient to confirm a rule.

---

#### **Glyph g1: Toggle the clicked cell**
- **Evidence**:  
  - Clicking **B** (g1, value 0) toggled **B** (from 0 to 1).  
  - Clicking **I** (g1, value 1) toggled **I** (from 1 to 0).  
- **Rule**: Regardless of the clicked cell's value (0 or 1), **g1 toggles only the clicked cell itself**.  
- **Unresolved**: No evidence of boundary effects or interactions with neighbors.  

---

#### **Glyph g2: Conditional Toggle (Cell, Above, Left)**
- **Evidence**:  
  - Clicking **E** (g2, value 1) toggled **B** (above), **D** (left), and **E** (itself).  
  - Clicking **D** (g2, value 1) toggled **A** (above) and **D** (itself).  
  - Clicking **D** (g2, value 0) toggled only **D** (itself).  
- **Rule**:  
  - If the clicked **g2 cell is 1**, toggle the **cell itself**, **the cell above (if it exists)**, and **the cell to the left (if it exists)**.  
  - If the clicked **g2 cell is 0**, [reuse skill: cell-toggle | when: cell clicked | provides: toggle cell value].  
- **Unresolved**: No evidence of toggling the cell to the right or below.  

---

#### **Glyph g3: Toggle the clicked cell**
- **Evidence**:  
  - Clicking **G** (g3, value 0) toggled **G** (from 0 to 1).  
  - Clicking **C** (g3, value 0) toggled **C** (from 0 to 1).  
  - Clicking **G** (g3, value 1) toggled **G** (from 1 to 0).  
- **Rule**: Regardless of the clicked cell's value (0 or 1), **g3 toggles only the clicked cell itself**.  
- **Unresolved**: No evidence of boundary effects or interactions with neighbors.  

---

### Application Procedure
To predict the board state after a click:  
1. Identify the glyph of the clicked cell.  
2. Check the cell's value (0 or 1) **before** the click.  
3. Apply the corresponding rule:  
   - **g1** or **g3**: [reuse skill: cell-toggle | when: cell clicked | provides: toggle cell value]  
   - **g2**: If the cell is 1, toggle the cell, its **above** neighbor (if any), and its **left** neighbor (if any). If the cell is 0, [reuse skill: cell-toggle | when: cell clicked | provides: toggle cell value].  
4. Apply changes **simultaneously** using the original board state.  

**Example**:  
Clicking **E** (g2, value 1) on a 3x3 board toggles **B**, **D**, and **E**.  
Clicking **A** (g2, value 1) toggles **A** (no above or left neighbors).  

---

### Notes
- The rules are consistent with all observed transitions in trajectory **H10**.  
- No evidence supports or contradicts interactions with right or bottom neighbors for **g2**.  
- **g1** and **g3** rules are fully supported by the data.
