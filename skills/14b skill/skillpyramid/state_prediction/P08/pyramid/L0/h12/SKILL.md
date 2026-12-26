---
name: state-prediction-p08-h12
description: |
  Skill for Instance P08
---

# Skill for Instance P08

## Glyph g1 Rules
**Evidence**:  
- **Step 2** (click B, g1=1): Clicked cell (B) flipped from 1→0, and down-left neighbor (D) flipped from 0→1.  
- **Step 6** (click E, g1=0): Clicked cell (E) flipped from 0→1, no neighbor changes.  

**Rule**:  
When clicking a **g1** cell:  
- If the cell is **1**, flip **self** and **down-left neighbor** (row+1, column-1).  
- If the cell is **0**, flip **self only**.  

**Application**:  
1. Identify the clicked cell's value (0 or 1).  
2. If value is 1: flip self and down-left neighbor (if within bounds).  
3. If value is 0: flip self only.  

---

## Glyph g2 Rules  
**Evidence**:  
- **Step 1** (click C, g2=0): Clicked cell (C) flipped from 0→1, no neighbor changes.  
- **Step 4** (click G, g2=1): Clicked cell (G) flipped from 1→0, no neighbor changes.  
- **Step 7** (click C, g2=1): Clicked cell (C) flipped from 1→0, no neighbor changes.  

**Rule**:  
When clicking a **g2** cell:  
- Always flip **self only**, regardless of its value.  

**Application**:  
1. Flip the clicked cell's value (0→1 or 1→0).  
2. No neighbor changes.  

---

## Glyph g3 Rules  
**Evidence**:  
- **Step 3** (click H, g3=1): Clicked cell (H) flipped from 1→0, and right neighbor (I) flipped from 1→0.  
- **Step 5** (click H, g3=0): Clicked cell (H) flipped from 0→1, no neighbor changes.  
- **Step 8** (click H, g3=0): Clicked cell (H) flipped from 0→1, no neighbor changes.  

**Rule**:  
When clicking a **g3** cell:  
- If the cell is **1**, flip **self** and **right neighbor** (row, column+1).  
- If the cell is **0**, flip **self only**.  

**Application**:  
1. Identify the clicked cell's value (0 or 1).  
2. If value is 1: flip self and right neighbor (if within bounds).  
3. If value is 0: flip self only.  

---

## Notes  
- **Boundary Clipping**: For edge cells, out-of-bounds neighbors (e.g., row 1, column 1's down-left neighbor) are ignored.  
- **Simultaneity**: All changes are applied based on the original board state before the click.  
- **Unresolved Cases**: No evidence of g1, g2, or g3 affecting other neighbors beyond the specified rules.
