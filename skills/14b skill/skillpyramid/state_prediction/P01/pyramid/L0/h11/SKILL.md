---
name: state-prediction-p01-h11
description: |
  Skill for Instance P01
---

### Skill for Instance P01

#### Glyph g1  
**Observations**: No clicks on g1 buttons (A, H, I) in the provided trajectory.  
**Evidence**: No recorded interactions with g1.  
**Conclusion**: The transition rules for g1 are **not determined** by this trajectory. Further data is required to infer its behavior.

---

#### Glyph g2  
**Observations**:  
- **Step 5**: Clicking F (g2, value 1) flips F and its **left neighbor E** (from 1→0).  
- **Step 6**: Clicking G (g2, value 1) flips G and its **right neighbor H** (from 0→1).  

**Inferred Rule**:  
When a **g2 button is clicked while it is 1**, it flips itself and the **adjacent neighbor in the direction away from the board edge** (left if on the right edge, right if on the left edge).  

**Application**:  
- If a g2 cell is clicked and is 1, identify the direction of the nearest edge (left/right). Flip the clicked cell and its neighbor in the opposite direction.  
- If the cell is not on an edge, the rule is **not tested** (no data).  

---

#### Glyph g3  
**Observations**:  
- **Step 1**: Clicking D (g3, value 0) flips only D (from 0→1).  
- **Step 2**: Clicking C (g3, value 1) flips C and its **left neighbor B** (from 1→0).  
- **Step 3**: Clicking C (g3, value 0) flips only C (from 0→1).  
- **Step 4**: Clicking D (g3, value 1) flips D and its **right neighbor E** (from 1→0).  

**Inferred Rule**:  
When a **g3 button is clicked**:  
- If it is **0**, only the **clicked cell flips** (self).  
- If it is **1**, it flips itself and the **adjacent neighbor in the direction away from the board edge** (left if on the right edge, right if on the left edge).  

**Application**:  
- For a g3 cell:  
  - Clicking **0** → flip only the clicked cell.  
  - Clicking **1** → flip the clicked cell and the neighbor in the direction away from the edge (left/right).  
- If the cell is in the middle (e.g., column 2), the rule is **not tested** (no data).  

---

### Unresolved Cases  
- **g1**: No observations; rules remain unknown.  
- **g2 and g3**: Edge-based neighbor behavior is inferred, but middle-cell interactions are untested.  
- **Chained effects**: The problem states to apply changes simultaneously and avoid chained clicks, so rules are applied strictly per-click without cascading.  

**Cited Trajectory**: H11 (steps 1–6).
