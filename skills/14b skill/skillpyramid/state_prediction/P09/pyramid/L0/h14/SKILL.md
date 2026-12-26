---
name: state-prediction-p09-h14
description: |
  Skill for Instance P09
---

# Skill for Instance P09

## Glyph g1 Rules
**Evidence:**  
- Clicking **D** (g1, 0) flipped **D**, **E**, and **G** (right and down neighbors).  
- Clicking **I** (g1, 0) only flipped **I** (no right/down neighbors).  

**Rule:**  
When a **g1** cell is clicked and its value is **0**, it flips **itself**, its **right neighbor**, and its **down neighbor** (if they exist).  

**Unresolved:**  
No evidence for g1 when clicked on **1**.  

---

## Glyph g2 Rules  
**Evidence:**  
- Clicking **F** (g2, 1) flipped **F** and its **left neighbor E**.  

**Rule:**  
When a **g2** cell is clicked and its value is **1**, it flips **itself** and its **left neighbor** (if it exists).  

**Unresolved:**  
No evidence for g2 when clicked on **0**.  

---

## Glyph g3 Rules  
**Evidence:**  
- Clicking **H** (g3, 0) and **B** (g3, 0) only flipped **themselves**.  

**Rule:**  
When a **g3** cell is clicked and its value is **0**, it flips **only itself**.  

**Unresolved:**  
No evidence for g3 when clicked on **1**.  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check its original value (0 or 1)**.  
3. **Apply the corresponding rule** for that glyph and value.  
   - For **g1 (0)**: Flip the cell, right, and down neighbors (if in bounds).  
   - For **g2 (1)**: Flip the cell and left neighbor (if in bounds).  
   - For **g3 (0)**: Flip only the cell.  
4. **Use original values** of all cells before applying changes.  

**Note:** Rules for **g1 (1)**, **g2 (0)**, and **g3 (1)** are **untested** and require further observation.
