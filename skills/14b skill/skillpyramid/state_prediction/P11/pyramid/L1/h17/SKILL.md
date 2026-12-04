---
name: state-prediction-p11-h17
description: |
  Skill for Instance P11 with reused cell toggle operation
---

# Skill for Instance P11

## Glyph g1
**Observations:**
- Clicking **g1 on a 0** cell (e.g., step 2: B=0) sets the cell and its adjacent cells to **1**.  
  - Before: `1 0 1 1 1 1 1 1 1` → After: `1 1 1 1 1 1 1 1 1`  
  - Adjacent cells (A, C, D, E) were already **1**, so no visible change.  
- Clicking **g1 on a 1** cell (e.g., step 4: B=1) toggles the cell to **0** and its **down-right neighbor (E)** to **0**.  
  - Before: `1 1 0 1 1 1 1 1 1` → After: `1 0 0 1 0 1 1 1 1`  

**Rule:**  
- **g1 on 0**: Set the cell and its adjacent cells to **1**.  
- **g1 on 1**: [reuse skill: cell-toggle | when: g1 on 1 | provides: toggle cell value] and set **down-right neighbor (E)** to **0**.  

**Uncertainty:**  
- No evidence for **g1 on 1** affecting other cells (e.g., A, C, D). Only **E** changed in step 4.  
- No observed behavior for **g1 on 1** when neighbors are **0**.

---

## Glyph g2
**Observations:**
- Clicking **g2 on a 0** cell (e.g., step 1: D=0) toggles the cell to **1**.  
  - Before: `1 0 1 0 1 1 1 1 1` → After: `1 0 1 1 1 1 1 1 1`  
- Clicking **g2 on a 1** cell (e.g., step 3: C=1) toggles the cell to **0**.  
  - Before: `1 1 1 1 1 1 1 1 1` → After: `1 1 0 1 1 1 1 1 1`  

**Rule:**  
- **g2**: [reuse skill: cell-toggle | when: any click | provides: toggle cell value]  
- **No effect on adjacent cells**.  

**Uncertainty:**  
- No evidence of neighbor changes for **g2**. All effects are **local**.

---

## Glyph g3
**Observations:**
- Clicking **g3 on a 1** cell (e.g., step 8: H=1) toggles the cell to **0** and its **right neighbor (I)** to **1**.  
  - Before: `1 0 0 1 1 0 0 1 0` → After: `1 0 0 1 1 0 0 0 1`  

**Rule:**  
- **g3 on 1**: [reuse skill: cell-toggle | when: g3 on 1 | provides: toggle cell value] and set **right neighbor (I)** to **1**.  

**Uncertainty:**  
- Only **one instance** observed (clicking H=1). No data for **g3 on 0** or other neighbor interactions.  
- Cannot confirm if **g3 on 0** behaves differently or if other neighbors (e.g., up/down) are affected.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s state (0 or 1)** before the click.  
3. Apply the glyph-specific rule:  
   - **g1**: Toggle or set adjacent cells based on the cell’s state.  
   - **g2**: [reuse skill: cell-toggle | when: any click | provides: toggle cell value]  
   - **g3**: Toggle the cell and its right neighbor (if 1).  
4. **Clip at board boundaries** and apply changes **simultaneously** using the original board state.  

**Note:** This skill is **provisional** due to limited data for **g1 on 1** and **g3**. Repeated observations are needed to confirm rules.
