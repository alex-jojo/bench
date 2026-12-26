---
name: state-prediction-p03-h08
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3 in Instance P03
---

### Skill: State-Transition Rules for Glyphs g1, g2, g3 in Instance P03

---

#### **Glyph g1**  
**Evidence from Trajectory H08:**  
- **Clicked on 0:**  
  - Example: Step 2 (clicking B, which was 0).  
  - **Effect:** Only the clicked cell (B) flips from 0 → 1. No neighbors changed.  
- **Clicked on 1:**  
  - Example: Step 3 (clicking B, which was 1).  
  - **Effect:** The clicked cell (B) flips from 1 → 0. Neighbors to the **right (C)** and **down (E)** also flip.  
  - **Rule:** When a g1 cell is 1, it flips itself, its right neighbor, and its down neighbor.  

**Application Procedure:**  
1. Identify the clicked g1 cell's original value (0 or 1).  
2. If 0: Flip only the clicked cell.  
3. If 1: Flip the clicked cell, its right neighbor, and its down neighbor.  
4. Apply changes simultaneously using the original board state.  

---

#### **Glyph g3**  
**Evidence from Trajectory H08:**  
- **Clicked on 1:**  
  - Example: Steps 1 and 4 (clicking E, which was 1).  
  - **Effect:** Only the clicked cell (E) flips from 1 → 0. No neighbors changed.  
- **Clicked on 0:**  
  - **No observed data** in the trajectory.  

**Application Procedure:**  
1. Identify the clicked g3 cell's original value (0 or 1).  
2. If 1: Flip only the clicked cell.  
3. If 0: **Unknown**—no observations in this trajectory.  

---

#### **Glyph g2**  
**Evidence from Trajectory H08:**  
- **No clicks on g2 cells (A, C, F)** in the recorded trajectory.  
- **No observed data** for g2.  

**Application Procedure:**  
- **Rules for g2 are unknown** based on the provided trajectory.  

---

### **Unresolved Cases**  
- **g3 (0):** No examples of clicking a g3 cell that was 0.  
- **g2:** No examples of clicking any g2 cell.  

### **Citations**  
- Trajectory H08: Steps 1–5 show transitions for g1 (B, H) and g3 (E).  

This skill is grounded in the observed transitions for g1 and g3, but g2 remains undetermined due to lack of data.
