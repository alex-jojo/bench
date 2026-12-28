---
name: state-prediction-p11-h08
description: |
  Skill Output
---

### Skill Output

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph **g2** delegates to the base-cell-flip skill for flipping the cell's value (0↔1) without affecting neighbors.  
**Supporting Evidence**:  
- Clicking **D** (g2, value 0) → D flips to 1 (no neighbors changed).  
- Clicking **C** (g2, value 1) → C flips to 0 (no neighbors changed).  
- Clicking **E** (g2, value 1) → E flips to 0 (no neighbors changed).  
- Clicking **D** (g2, value 1) → D flips to 0 (no neighbors changed).  

**Application Procedure**:  
When a cell with glyph **g2** is clicked:  
1. [reuse skill: base-cell-flip | when: glyph g2 | provides: flip cell without neighbors]  

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph **g3** flips its value (0→1 or 1→0) **and affects the cell to its right**.  
**Supporting Evidence**:  
- Clicking **H** (g3, value 1) → H flips to 0, and **I** (right neighbor) flips from 0→1.  
- Clicking **I** (g3, value 1) → I flips to 0 (no right neighbor to affect).  

**Neighbor Table for g3**:  
- If clicked cell is **1** and neighbor is **0**: neighbor becomes **1**.  
- If clicked cell is **1** and neighbor is **1**: neighbor becomes **0**.  
- If clicked cell is **0**: no neighbor changes (untested).  

**Application Procedure**:  
When a cell with glyph **g3** is clicked:  
1. [reuse skill: base-cell-flip | when: glyph g3 | provides: flip cell without neighbors]  
2. If the cell is not the rightmost column:  
   - Check the original value of the clicked cell (before flip).  
   - Check the original value of the right neighbor.  
   - Apply the neighbor table for g3 based on the original clicked value and neighbor value.  

---

### Summary  
- **g2**: Delegates to base-cell-flip for flipping the cell (0↔1) without neighbors.  
- **g3**: Flip cell and affect right neighbor (if applicable).  
- **g1**: Rules unknown; no evidence in the provided trajectory.  

This skill applies to the given instance, but **g1** remains untested and requires additional data for full rule determination.
