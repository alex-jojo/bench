---
name: state-prediction-p08-h07
description: |
  Skill for Instance P08
---

### Skill for Instance P08

#### Glyph g1
**Evidence**:  
- **Click E (g1, value 1)**: Flips E to 0 (only self).  
- **Click B (g1, value 0)**: Flips B to 1 and E (down neighbor) from 0 to 1.  

**Rule**:  
- If the clicked cell is **1**, flip **only the clicked cell**.  
- If the clicked cell is **0**, flip **the clicked cell and its down neighbor** (if within bounds).  

**Application**:  
- For any g1 cell, check its value before clicking.  
  - If **1**, flip it.  
  - If **0**, flip it and the cell directly below (e.g., B → E, C → F, G → H, etc.).  

---

#### Glyph g2  
**Evidence**:  
- **Click D (g2, value 1)**: Flips D to 0 (only self).  

**Rule**:  
- If the clicked cell is **1**, flip **only the clicked cell**.  
- **Uncertainty**: No observed data for g2 clicked on **0**.  

**Application**:  
- For any g2 cell, if it is **1**, flip it.  
- If clicked on **0**, the effect is **untested** and **unknown**.  

---

#### Glyph g3  
**Evidence**:  
- **Click F (g3, value 1)**: Flips F to 0 (only self).  
- **Click A (g3, value 1)**: Flips A to 0 (only self).  

**Rule**:  
- If the clicked cell is **1**, flip **only the clicked cell**.  
- **Uncertainty**: No observed data for g3 clicked on **0**.  

**Application**:  
- For any g3 cell, if it is **1**, flip it.  
- If clicked on **0**, the effect is **untested** and **unknown**.  

---

### Summary  
- **g1** has a clear rule for both 0 and 1.  
- **g2** and **g3** only have observed behavior for **1** (flip self). Their behavior for **0** remains **untested** and requires further data.  
- All changes occur **simultaneously** using the original board state.  
- **No chained clicks** or boundary clipping beyond the grid is triggered.  

**Trajectory H07** confirms the g1 rule and partial rules for g2/g3. Unresolved cases (g2/g3 on 0) are marked as untested.
