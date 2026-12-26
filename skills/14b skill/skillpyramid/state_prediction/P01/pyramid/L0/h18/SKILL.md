---
name: state-prediction-p01-h18
description: |
  Skill for Instance P01
---

# Skill for Instance P01

## Glyph g1
**Rule**:  
When a **g1** cell is clicked:
- If the cell's **original value is 0**, flip the **clicked cell** and its **down neighbor** (if within bounds).  
- If the cell's **original value is 1**, flip only the **clicked cell**.  

**Evidence**:  
- Clicking **H (g1, value 1)** flipped only H (from 1→0).  
- Clicking **A (g1, value 0)** flipped A (0→1) and its down neighbor **D (1→0)**.  

**Uncertainty**:  
No evidence for boundary cases (e.g., clicking a **g1** cell in row 3, column x).  

---

## Glyph g2
**Rule**:  
When a **g2** cell is clicked, **always flip the clicked cell** and its **right neighbor** (if within bounds).  

**Evidence**:  
- Clicking **G (g2, value 1)** flipped G (1→0) and its right neighbor **H (0→1)**.  
- Clicking **E (g2, value 1)** flipped E (1→0) and its right neighbor **F (0→1)**.  
- Clicking **E (g2, value 0)** flipped E (0→1) and its right neighbor **F (1→0)**.  

**Uncertainty**:  
No evidence for boundary cases (e.g., clicking a **g2** cell in column 3).  

---

## Glyph g3
**Rule**:  
When a **g3** cell is clicked, **always flip the clicked cell** and its **right neighbor** (if within bounds).  

**Evidence**:  
- Clicking **D (g3, value 1)** flipped D (1→0) and its right neighbor **E (1→0)**.  

**Uncertainty**:  
Only one observed click for **g3**. No evidence for boundary cases or interactions with 0-values.  

---

## Application Procedure
To predict the board after a click:  
1. Identify the **glyph** of the clicked cell.  
2. Check the **original value** of the clicked cell (0 or 1).  
3. Apply the **glyph-specific rule** (above), **clipping at boundaries**.  
4. Update **all affected cells simultaneously** using the **original board state**.  

**Example**:  
If a **g1** cell in row 2, column 1 (value 0) is clicked:  
- Flip the cell (0→1) and its down neighbor (row 3, column 1).  
- If the down neighbor is out of bounds (e.g., row 3, column 3), only the clicked cell flips.  

**Note**: This skill is derived from the trajectory **H18** and assumes consistency across boards.
