---
name: state-prediction-p09-h13
description: |
  Skill for Instance P09
---

# Skill for Instance P09

## Glyph g1
**Evidence:**  
- Clicking **E** (g1, original value 0) flipped E and its right neighbor **F** (from 1→0).  
- Clicking **D** (g1, original value 0) flipped D and its right neighbor **E** (from 0→1).  

**Rule:**  
When a **g1** button is clicked with original value **0**, it flips the clicked cell and its **right neighbor** (if it exists).  

**Unresolved Cases:**  
- No observations for **g1** clicked with original value **1**.  

---

## Glyph g2
**Evidence:**  
- Clicking **C** (g2, original value 1) flipped C and its **left neighbor** **B** (from 0→1).  

**Rule:**  
When a **g2** button is clicked with original value **1**, it flips the clicked cell and its **left neighbor** (if it exists).  

**Unresolved Cases:**  
- No observations for **g2** clicked with original value **0**.  

---

## Glyph g3
**Evidence:**  
- Clicking **H** (g3, original value 1) flipped only H.  
- Clicking **B** (g3, original value 1) flipped only B.  
- Clicking **G** (g3, original value 0) flipped only G.  
- Clicking **H** (g3, original value 0) flipped only H.  

**Rule:**  
When a **g3** button is clicked, it **always flips the clicked cell** regardless of its original value.  

**Unresolved Cases:**  
- No evidence of neighbor effects for **g3**.  

---

## Application Procedure
1. **Identify the glyph** of the clicked button.  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the rule** for the glyph:  
   - **g1 (original 0):** Flip clicked cell and right neighbor.  
   - **g2 (original 1):** Flip clicked cell and left neighbor.  
   - **g3:** Flip clicked cell only.  
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1).  

**Cited Trajectories:**  
- **H13** (steps 2, 4, 7, 8 for g1/g2/g3).  

**Uncertainty:**  
- Rules for **g1 (original 1)** and **g2 (original 0)** are not observed in this trajectory.
