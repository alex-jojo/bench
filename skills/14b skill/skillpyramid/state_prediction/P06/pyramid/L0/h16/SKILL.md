---
name: state-prediction-p06-h16
description: |
  Provisional Skill for Instance P06
---

# Provisional Skill for Instance P06

## Glyph g1
**Rule**: When a **g1** cell is clicked and it contains a **1**, flip the cell itself, the cell to its **right** (if within bounds), and the cell **below** (if within bounds).  
**Evidence**:  
- Clicking **E** (g1, value 1) flipped E (2,2), F (2,3), and H (3,2) in step 2.  
- Clicking **G** (g1, value 1) flipped G (3,1) and H (3,2) in step 4 (no cell below G, so only right neighbor H was flipped).  
**Application**: Identify the clicked cell's position. Flip itself, its right neighbor (if exists), and its below neighbor (if exists).  

---

## Glyph g2
**Rule**: When a **g2** cell is clicked and it contains a **1**, flip the cell itself and the cell to its **left** (if within bounds).  
**Evidence**:  
- Clicking **C** (g2, value 1) flipped C (1,3) and B (1,2) in step 1.  
- Clicking **A** (g2, value 1) flipped only A (1,1) in step 5 (no left neighbor).  
**Application**: Identify the clicked cell's position. Flip itself and its left neighbor (if exists).  

---

## Glyph g3
**Rule**: When a **g3** cell is clicked and it contains a **1**, flip the cell itself.  
**Evidence**:  
- Clicking **F** (g3, value 1) flipped only F (2,3) in step 3.  
- Clicking **B** (g3, value 1) flipped only B (1,2) in step 6.  
**Application**: Flip the clicked cell itself.  

---

## Uncertainty
- **Unobserved Cases**: The rules for clicking a **0** (e.g., flipping behavior when the clicked cell is 0) are **not established** by this trajectory.  
- **Untested Possibilities**: The rules for g1, g2, and g3 when clicking a **0** remain unknown. No evidence from this trajectory supports or rules out alternate behaviors for 0s.  

This skill applies to transitions from the observed states in trajectory H16 and assumes the rules are consistent across boards.
