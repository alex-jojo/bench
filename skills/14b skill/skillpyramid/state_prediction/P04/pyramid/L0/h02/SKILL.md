---
name: state-prediction-p04-h02
description: |
  Skill for Instance P04
---

# Skill for Instance P04

## Glyph g1
**Evidence**:  
- Clicking **D** (g1, value 1) in step 2 caused only **D** to flip from 1→0.  
- Clicking **G** (g1, value 1) in step 4 caused only **G** to flip from 1→0.  

**Rule**:  
When a **g1** cell is clicked and its value is **1**, it flips to **0**. No neighbors are affected.  
**Boundary Behavior**: Applies regardless of position (e.g., edge cells).  
**Uncertainty**: No evidence for **g1** clicked on **0**.

---

## Glyph g2
**Evidence**:  
- Clicking **H** (g2, value 0) in step 1 caused **H** (0→1) and its **right neighbor I** (1→0) to flip.  
- Clicking **B** (g2, value 0) in step 3 caused **B** (0→1) and its **right neighbor C** (0→1) to flip.  

**Rule**:  
When a **g2** cell is clicked and its value is **0**, it and its **right neighbor** flip.  
**Boundary Behavior**: If the clicked cell is in the rightmost column (e.g., **I**), only the clicked cell is flipped (no right neighbor).  
**Uncertainty**: No evidence for **g2** clicked on **1**.

---

## Glyph g3
**Evidence**:  
No **g3** cells were clicked in the recorded trajectory (H02).  

**Rule**:  
**Unknown**. No observed interactions with **g3** cells in this instance.  
**Uncertainty**: Requires further data to infer rules for **g3**.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell’s original value** (0 or 1).  
3. Apply the corresponding rule:  
   - **g1**: Flip the clicked cell if it was **1**.  
   - **g2**: Flip the clicked cell and its **right neighbor** if it was **0**.  
   - **g3**: **Unknown**—no rule defined.  
4. **Clip at board boundaries** (e.g., ignore nonexistent neighbors).  
5. **Update all cells simultaneously** using the original board state.  

**Note**: This skill is derived from trajectory H02. For **g3**, additional observations are required to define its rules.
