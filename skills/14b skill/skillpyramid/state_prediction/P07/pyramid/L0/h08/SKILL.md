---
name: state-prediction-p07-h08
description: |
  State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Glyph g1
**Evidence**: Clicked on G (row 3, column 1) when it was 1. The clicked cell flipped from 1 to 0, and no neighbors changed.  
**Rule**: When a **g1** cell is clicked and its value is **1**, it **flips to 0** and **no neighbors are affected**.  
**Uncertainty**: No observed transitions for **g1** when clicked on **0**. The rule for **g1** on **0** is **unknown**.

---

## Glyph g2
**Evidence**:  
- Clicked on F (row 2, column 3) when it was **0**: flipped to **1**, no neighbors changed.  
- Clicked on H (row 3, column 2) when it was **1**: flipped to **0**, and right neighbor I (1) flipped to **0**.  
- Clicked on F (row 2, column 3) when it was **1**: flipped to **0**, no change to right neighbor I (0).  

**Rule**:  
- When a **g2** cell is clicked and its value is **0**, it **flips to 1** and **no neighbors are affected**.  
- When a **g2** cell is clicked and its value is **1**, it **flips to 0**, and the **right neighbor is flipped if it was 1** (otherwise unchanged).  

**Application Procedure**:  
- For a **g2** click, check the clicked cell's original value.  
  - If **0**: flip only the clicked cell.  
  - If **1**: flip the clicked cell and the **right neighbor** (if the right neighbor was **1**).  

---

## Glyph g3
**Evidence**:  
- Clicked on E (row 2, column 2) when it was **0**: flipped to **1**, left neighbor D (0) flipped to **1**.  
- Clicked on D (row 2, column 1) when it was **1**: flipped to **0**, cell above (A, 1) flipped to **0**.  

**Rule**:  
- When a **g3** cell is clicked and its value is **0**, it **flips to 1**, and the **left neighbor is flipped**.  
- When a **g3** cell is clicked and its value is **1**, it **flips to 0**, and the **cell above is flipped**.  

**Application Procedure**:  
- For a **g3** click, check the clicked cell's original value.  
  - If **0**: flip the clicked cell and the **left neighbor**.  
  - If **1**: flip the clicked cell and the **cell above**.  

---

## Summary of Rules
- **g1**: Only tested for **1** → flip self.  
- **g2**:  
  - **0** → flip self.  
  - **1** → flip self and right neighbor (if neighbor was **1**).  
- **g3**:  
  - **0** → flip self and left neighbor.  
  - **1** → flip self and cell above.  

**Unresolved Cases**:  
- **g1** when clicked on **0**.  
- **g2** when clicked on **1** with non-right neighbors (e.g., left or up/down).  
- **g3** when clicked on **0** with non-left neighbors.  

**Trajectory ID**: H08 (all transitions in this trajectory are consistent with the above rules).
