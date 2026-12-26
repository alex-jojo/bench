---
name: state-prediction-p02-h13
description: |
  Skill for Instance P02
---

### Skill for Instance P02

#### Glyph g1
**Evidence**:  
- Clicking H (g1) when it was 1 (step5) flipped only the clicked cell (H:1→0).  
- No observations for g1 when clicked on 0.  

**Rule**:  
- When a **g1** cell is clicked and its value is **1**, flip **only the clicked cell**.  
- When clicked on **0**, the effect is **unknown** (no data).  

**Application**:  
- If the clicked g1 cell is **1**, flip it.  
- If the clicked g1 cell is **0**, assume only the clicked cell is flipped (hypothetical, not confirmed by data).  

---

#### Glyph g2  
**Evidence**:  
- Clicking E (g2) when it was 1 (steps4 and 6) flipped only the clicked cell (E:1→0).  
- No observations for g2 when clicked on 0.  

**Rule**:  
- When a **g2** cell is clicked and its value is **1**, flip **only the clicked cell**.  
- When clicked on **0**, the effect is **unknown** (no data).  

**Application**:  
- If the clicked g2 cell is **1**, flip it.  
- If the clicked g2 cell is **0**, assume only the clicked cell is flipped (hypothetical, not confirmed by data).  

---

#### Glyph g3  
**Evidence**:  
- Clicking G (g3) when it was **1** (step1): flipped G and its **right neighbor** (H:0→1).  
- Clicking B (g3) when it was **1** (step3): flipped B and its **down neighbor** (E:0→1).  
- Clicking G (g3) when it was **0** (step2): flipped only the clicked cell (G:0→1).  

**Rule**:  
- When a **g3** cell is clicked:  
  - If the value is **1**, flip the **clicked cell** and its **down neighbor** (if exists). If no down neighbor (e.g., last row), flip the **right neighbor** instead.  
  - If the value is **0**, flip **only the clicked cell**.  

**Application**:  
- For a clicked g3 cell:  
  1. Check its value.  
  2. If **1**:  
     - Flip the clicked cell.  
     - If the cell has a **down neighbor**, flip it.  
     - If no down neighbor (e.g., row 3), flip the **right neighbor**.  
  3. If **0**: Flip only the clicked cell.  

---

### Unresolved Cases  
- **g1 and g2** when clicked on **0** are **not observed**. The rules for these cases are **hypothetical** (assume only the clicked cell is flipped).  
- **g3** rules are fully supported by observations, including boundary behavior (e.g., flipping right neighbor when down neighbor is absent).  

### Summary  
- **g1 and g2** flip only the clicked cell when **1** (observed).  
- **g3** flips the clicked cell and a neighbor (down or right) when **1**, and only the clicked cell when **0**.  
- Apply rules **simultaneously** using the original board state.
