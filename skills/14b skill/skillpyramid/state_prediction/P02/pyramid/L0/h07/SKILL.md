---
name: state-prediction-p02-h07
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Glyph g1
**Rule**:  
- If the clicked cell is **0**, flip it to **1**.  
- If the clicked cell is **1**, flip it to **0** and also flip the **cell directly above** (if it exists).  

**Evidence**:  
- **Step 5**: Clicking H (g1, value 0) flipped itself only (0→1).  
- **Step 7**: Clicking H (g1, value 1) flipped itself (1→0) and the cell above (E) from 1→0.  

**Application**:  
- Check the original value of the clicked cell.  
- For **0**, flip only the clicked cell.  
- For **1**, flip the clicked cell and the cell above (clip at boundaries).  

---

## Glyph g2
**Rule**:  
- Always flip the **clicked cell** to the opposite value (0→1 or 1→0), regardless of its original state.  

**Evidence**:  
- **Step 1**: Clicking C (g2, value 1) flipped it to 0.  
- **Step 4**: Clicking E (g2, value 0) flipped it to 1.  

**Application**:  
- Flip the clicked cell only. No neighbor changes.  

---

## Glyph g3
**Rule**:  
- If the clicked cell is **0**, flip it to **1**.  
- If the clicked cell is **1**, flip it to **0** and also flip the **cell directly to the right** (if it exists).  

**Evidence**:  
- **Step 2**: Clicking I (g3, value 0) flipped it to 1.  
- **Step 3**: Clicking B (g3, value 1) flipped it to 0 and the right neighbor (C) from 0→1.  

**Application**:  
- Check the original value of the clicked cell.  
- For **0**, flip only the clicked cell.  
- For **1**, flip the clicked cell and the cell to the right (clip at boundaries).  

---

## Unresolved Cases  
- **g1**: No evidence for clicking a 1 in the top row (e.g., A) or a 0 in the bottom row (e.g., G).  
- **g3**: No evidence for clicking a 1 in the rightmost column (e.g., I).  
- **g2**: No evidence for clicking a 1 in a corner or edge.  

The rules are inferred from the provided trajectory and apply to the observed transitions. Edge cases may behave as described but are not explicitly tested.
