---
name: state-prediction-p02-h12
description: |
  Skill: State Transition Rules for Glyphs g1, g2, and g3
---

# Skill: State Transition Rules for Glyphs g1, g2, and g3

## Glyph g1
**Evidence**:  
- Clicking **F** (g1, value 1) in trajectory H12 flipped **F** and its **down neighbor I** (from 1→0).  
- No other g1 clicks observed in the trajectory.

**Rule**:  
When a **g1** cell is clicked **while its value is 1**, flip:  
- The **clicked cell itself** (self).  
- The **down neighbor** (cell directly below).  
- If the down neighbor is out of bounds (e.g., bottom row), it is **clipped** and unchanged.  

**Application**:  
1. Check the clicked cell's value (0 or 1).  
2. If value is **1**:  
   - Flip the clicked cell.  
   - Flip the **down neighbor** (if in bounds).  
3. If value is **0**: **Unknown** (no observed data).  

---

## Glyph g2  
**Evidence**:  
- Clicking **E** (g2, value 1) and **C** (g2, value 1) in trajectory H12 flipped **only the clicked cell** (no neighbor changes).  

**Rule**:  
When a **g2** cell is clicked **while its value is 1**, flip:  
- The **clicked cell itself** (self).  
- **No neighbors** are affected.  

**Application**:  
1. Check the clicked cell's value (0 or 1).  
2. If value is **1**:  
   - Flip the clicked cell.  
   - **No neighbors** are updated.  
3. If value is **0**: **Unknown** (no observed data).  

---

## Glyph g3  
**Evidence**:  
- Clicking **B** (g3, value 0) and **D** (g3, value 0) in trajectory H12 flipped **only the clicked cell** (no neighbor changes).  

**Rule**:  
When a **g3** cell is clicked **while its value is 0**, flip:  
- The **clicked cell itself** (self).  
- **No neighbors** are affected.  

**Application**:  
1. Check the clicked cell's value (0 or 1).  
2. If value is **0**:  
   - Flip the clicked cell.  
   - **No neighbors** are updated.  
3. If value is **1**: **Unknown** (no observed data).  

---

## Unresolved Cases  
- **g1 clicked on 0**: No data in trajectory.  
- **g2 clicked on 0**: No data in trajectory.  
- **g3 clicked on 1**: No data in trajectory.  

**Note**: Rules apply only to the conditions observed in the trajectory. Other scenarios require further testing.
