---
name: state-prediction-p03-h11
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Evidence:**  
- **Click on 0 (Step 2):** Clicking B (g1, value 0) flipped only the clicked cell (B).  
- **Click on 1 (Step 3):** Clicking B (g1, value 1) flipped the clicked cell (B) and its right neighbor (C).  

**Rule:**  
When a **g1** cell is clicked:  
- If the cell is **0**, flip only the clicked cell.  
- If the cell is **1**, flip the clicked cell and its **right neighbor**.  

**Application:**  
Identify the clicked cell's value. If 0, flip only it. If 1, flip it and the right neighbor.  

---

## Glyph g2
**Evidence:**  
- **Click on 1 (Step 4):** Clicking C (g2, value 1) flipped the clicked cell (C) and its **left neighbor** (B).  

**Rule:**  
When a **g2** cell is clicked:  
- If the cell is **1**, flip the clicked cell and its **left neighbor**.  

**Unresolved:**  
No observations for clicking a **g2** cell with value **0**.  

**Application:**  
If the clicked cell is **1**, flip it and the left neighbor. For **0**, the rule is unknown.  

---

## Glyph g3
**Evidence:**  
- **Click on 0 (Step 1):** Clicking E (g3, value 0) flipped only the clicked cell (E).  

**Rule:**  
When a **g3** cell is clicked:  
- If the cell is **0**, flip only the clicked cell.  

**Unresolved:**  
No observations for clicking a **g3** cell with value **1**.  

**Application:**  
If the clicked cell is **0**, flip only it. For **1**, the rule is unknown.  

---

**Summary:**  
Rules for **g1** and **g2** are partially determined from observed transitions. **g3** has only one observed case. Unresolved cases (e.g., g2 on 0, g3 on 1) cannot be confirmed with the provided data. Apply known rules strictly, and avoid assumptions for untested scenarios.  

**Trajectory Evidence:**  
- **g1:** H11 Steps 2–3.  
- **g2:** H11 Step 4.  
- **g3:** H11 Step 1.
