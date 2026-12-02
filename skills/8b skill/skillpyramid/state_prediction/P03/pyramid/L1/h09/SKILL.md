---
name: state-prediction-p03-h09
description: |
  Skill for P03 Instance with cell toggling via reusable operation
---

# Skill for P03 Instance

## Glyph Transition Rules

### g1 (Buttons: B, H, I)
**Rule:** Clicking a g1 cell toggles its value. Neighboring cells are unchanged.  
**Evidence:**  
- Clicking H (g1, value 1) toggled it to 0 (H09 step 1).  
- Clicking I (g1, value 0) would toggle it to 1 (unobserved but implied by symmetry).  
**Unresolved:** No evidence of neighbor toggling for g1.  

### g2 (Buttons: A, C, F)
**Rule:** Clicking a g2 cell toggles its value. Neighboring cells are unchanged.  
**Evidence:**  
- Clicking C (g2, value 0) toggled it to 1 (H09 step 3).  
- Clicking A (g2, value 1) would toggle it to 0 (unobserved).  
**Unresolved:** No evidence of neighbor toggling for g2.  

### g3 (Buttons: D, E, G)
**Rule:** Clicking a g3 cell toggles its value. Neighboring cells are unchanged.  
**Evidence:**  
- Clicking D (g3, value 1) toggled it to 0 (H09 step 2).  
- Clicking G (g3, value 1) toggled it to 0 (H09 step 4).  
- Clicking D (g3, value 0) toggled it to 1 (H09 step 5).  
**Unresolved:** No evidence of neighbor toggling for g3.  

## Application Procedure
1. **Identify Glyph:** Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Check Value:** Note the current value (0 or 1) of the clicked cell.  
3. [reuse skill: toggle-cell-value | when: cell is clicked | provides: value toggle]  
4. **Leave Neighbors:** Do not alter neighboring cells.  

## Notes
- **Boundary Handling:** The rules apply to all cells, including edges (e.g., clicking a corner cell affects only its adjacent cells).  
- **Unresolved Cases:** The problem statement mentions neighbor interactions, but the observed trajectory provides no evidence of such effects. The skill assumes neighbor invariance based on available data.  
- **General Applicability:** Rules apply to any board configuration and goals, as per the problem's requirement for reusable skills.
