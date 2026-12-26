---
name: state-prediction-p09-h02
description: |
  Skill for Instance P09
---

# Skill for Instance P09

## Glyph g1
**Evidence:**  
- Clicking D (g1) when it was 1 flipped D, E (right), and G (down).  
- Clicking D (g1) when it was 0 flipped D and E (right), but not G (down).  
- Clicking I (g1) when it was 1 flipped only I (no right/down neighbors).  

**Rule:**  
When a **g1** cell is clicked:  
- If the cell is **1**, flip the clicked cell and its **right** and **down** neighbors (clip at boundaries).  
- If the cell is **0**, flip the clicked cell and its **right** neighbor only.  

**Application:**  
For any g1 cell, check its original value. Apply the corresponding flip to itself and specified neighbors using the original board state.  

---

## Glyph g3  
**Evidence:**  
- Clicking B (g3) when it was 1 flipped B and its **down** neighbor E.  
- Clicking B (g3) when it was 0 flipped B and its **down** neighbor E.  

**Rule:**  
When a **g3** cell is clicked, **always** flip the clicked cell and its **down** neighbor (clip at boundaries), regardless of the cell’s original value (0 or 1).  

**Application:**  
For any g3 cell, flip the clicked cell and its **down** neighbor using the original board state.  

---

## Glyph g2  
**Observations:**  
No clicks on g2 cells (A, C, F, H) were recorded in the provided trajectory.  

**Conclusion:**  
**No evidence** is available to determine the transition rules for **g2** in this instance.  

**Application:**  
Cannot be determined from the given data. Further observations are required.  

---

### Summary  
- **g1** and **g3** rules are supported by the trajectory.  
- **g2** rules are **undetermined** due to lack of data.  
- Always apply rules using the **original board state** and **clip at boundaries**.
