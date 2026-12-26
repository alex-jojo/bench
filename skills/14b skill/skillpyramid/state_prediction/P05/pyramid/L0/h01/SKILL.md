---
name: state-prediction-p05-h01
description: |
  Skill for Instance P05
---

### Skill for Instance P05

#### Glyph g1
**Evidence**:  
- **Step 5**: Clicking **F** (g1, original value 0) flipped the **down-right neighbor (I)** from 0 to 1.  
- **Step 7**: Clicking **H** (g1, original value 1) flipped the **clicked cell** from 1 to 0.  

**Rule**:  
When a cell with glyph **g1** is clicked:  
- If the **original value is 0**, flip the **down-right neighbor**.  
- If the **original value is 1**, flip the **clicked cell** itself.  

**Application**:  
1. Identify the clicked cell's original value (0 or 1).  
2. If original value is **0**, locate the **down-right neighbor** (if within bounds) and flip it.  
3. If original value is **1**, flip the **clicked cell**.  

**Uncertainty**:  
No evidence for cases where the clicked cell is 0 and the down-right neighbor is 1 (e.g., (0,1) in the neighbor_table).  

---

#### Glyph g2  
**Evidence**:  
- **Step 2**: Clicking **G** (g2, original value 0) flipped the **clicked cell** from 0 to 1.  
- **Step 3**: Clicking **C** (g2, original value 1) flipped the **clicked cell** from 1 to 0.  
- **Step 4**: Clicking **G** (g2, original value 0) had **no effect**.  

**Rule**:  
When a cell with glyph **g2** is clicked:  
- If the **original value is 1**, flip the **clicked cell**.  
- If the **original value is 0**, the **clicked cell** may or may not flip, depending on unobserved conditions (e.g., neighbor states).  

**Application**:  
1. If the clicked cell is **1**, flip it.  
2. If the clicked cell is **0**, no guaranteed effect; further data is needed to determine neighbor interactions.  

**Uncertainty**:  
Inconsistent behavior when the clicked cell is 0 (e.g., step 2 vs. step 4). No clear stencil or neighbor_table derived from the given data.  

---

#### Glyph g3  
**Evidence**:  
- **Step 1**: Clicking **E** (g3, original value 1) flipped the **clicked cell** from 1 to 0 and the **right neighbor (F)** from 0 to 1.  
- **Step 6**: Clicking **D** (g3, original value 0) flipped the **clicked cell** from 0 to 1 and the **right neighbor (E)** from 0 to 1.  

**Rule**:  
When a cell with glyph **g3** is clicked:  
- Flip the **clicked cell** (regardless of original value).  
- Flip the **right neighbor** (regardless of original value).  

**Application**:  
1. Flip the **clicked cell** (0→1 or 1→0).  
2. Flip the **right neighbor** (if within bounds).  

**Uncertainty**:  
No evidence for cases where the right neighbor is 1 and the clicked cell is 0 or 1 (e.g., (0,1) or (1,1) in the neighbor_table).  

---

### Summary  
- **g1**: Flips the clicked cell (if 1) or the down-right neighbor (if 0).  
- **g2**: Flips the clicked cell if it is 1; behavior for 0 is inconclusive.  
- **g3**: Flips the clicked cell and its right neighbor.  

**Unresolved Cases**:  
- g2's rule when the clicked cell is 0.  
- Neighbor interactions for g1 and g3 when the neighbor is 1.  

**Trajectory Cited**: H01 (steps 1, 2, 3, 4, 5, 6, 7).
