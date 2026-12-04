---
name: state-prediction-p11-h18
description: |
  Provisional Skill for Instance P11 with toggling delegation
---

### Provisional Skill for Instance P11

#### **Glyph g1**
- **Observations**:  
  - Clicking **F (g1)** when it was **0** toggled itself (F) and the cell to the left (E).  
  - Clicking **G (g1)** when it was **0** toggled only itself (no left neighbor exists in column 1).  
  - Clicking **G (g1)** when it was **1** toggled only itself (no evidence of left/right neighbor toggles).  
- **Rule**:  
  - When **clicked on 0**, toggle **itself** and the **cell to the left** (if it exists).  
  - When **clicked on 1**, toggle **only itself**.  
- **Application**:  
  - Identify the cell's value before the click.  
  - If **0**, [reuse skill: cell-toggle | when: clicked on 0 | provides: toggle clicked cell] and toggle the left neighbor (if within bounds).  
  - If **1**, [reuse skill: cell-toggle | when: clicked on 1 | provides: toggle clicked cell].

#### **Glyph g2**
- **Observations**:  
  - Clicking **D (g2)** and **E (g2)** when they were **0** toggled only themselves.  
- **Rule**:  
  - When **clicked on 0**, toggle **only itself**.  
- **Application**:  
  - If the cell is **0**, [reuse skill: cell-toggle | when: clicked on 0 | provides: toggle clicked cell].  
  - **Unresolved**: No observations for g2 clicked on **1**; behavior is unknown.

#### **Glyph g3**
- **Observations**:  
  - No clicks on **A, H, or I (g3)** in the trajectory.  
- **Rule**:  
  - **Unresolved**: No data to infer behavior for g3.

---

### Summary of Evidence and Uncertainty
- **g1**: Confirmed rules for 0 and 1 based on toggling patterns. Clicking on 0 affects left neighbor; clicking on 1 affects only itself.  
- **g2**: Only tested on 0 (toggles itself). Behavior for 1 is **untested**.  
- **g3**: **No observations**; rules cannot be inferred.
