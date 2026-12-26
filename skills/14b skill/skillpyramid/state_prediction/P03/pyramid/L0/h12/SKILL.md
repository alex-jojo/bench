---
name: state-prediction-p03-h12
description: |
  Skill for Instance P03
---

### Skill for Instance P03

#### Glyph g1
**Evidence**:  
- Clicking **B (g1)** when it was **0** flipped it to **1** (Step 3).  
- Clicking **I (g1)** when it was **1** flipped it to **0** (Step 2).  

**Rule**:  
Clicking a **g1** cell toggles its value **regardless of its original state (0 or 1)**. No neighbor effects observed.  

**Application**:  
When a **g1** cell is clicked, its value flips. This applies to all positions with **g1**.  

---

#### Glyph g2
**Evidence**:  
- Clicking **A (g2)** when it was **0** flipped it to **1** (Step 1).  
- Clicking **A (g2)** again when it was **0** (Step 4) **did not** flip it, but its right neighbor **B** was **1** in that state.  
- Clicking **F (g2)** when it was **0** flipped it to **1** (Step 6).  

**Rule**:  
When a **g2** cell is clicked **as 0**, it flips **only if its right neighbor is also 0**. If the right neighbor is **1**, the clicked cell remains unchanged.  
- No data for **g2** when clicked as **1** (no observed transitions).  

**Application**:  
- For a **g2** cell:  
  1. Check its original value (0 or 1).  
  2. If **0**, check its right neighbor.  
     - If right neighbor is **0**, toggle the clicked cell.  
     - If right neighbor is **1**, no change.  
  3. If **1**, **no effect** (untested, but no evidence of neighbor effects).  

---

#### Glyph g3
**Evidence**:  
- Clicking **D (g3)** when it was **1** had **no effect** (Step 5).  
- No other **g3** clicks observed in this trajectory.  

**Rule**:  
When a **g3** cell is clicked **as 1**, it has **no effect**.  
- **No data** for **g3** when clicked as **0**.  

**Application**:  
- For a **g3** cell:  
  1. If its original value is **1**, clicking it does **nothing**.  
  2. If its original value is **0**, **behavior is unknown** (no observations in this trajectory).  

---

### Summary  
- **g1** and **g2** have rules based on the clicked cell's original value and neighbor states.  
- **g3** only has evidence for clicks on **1**, which do nothing.  
- **Unresolved cases**:  
  - **g2** when clicked as **1**.  
  - **g3** when clicked as **0**.  
  - No neighbor effects for **g1** or **g3** (except **g2**'s right-neighbor condition).  

**Cited Trajectory IDs**: H12 (Steps 1–6).
