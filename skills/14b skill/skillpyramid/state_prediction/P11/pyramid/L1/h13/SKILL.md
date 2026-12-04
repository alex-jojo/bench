---
name: state-prediction-p11-h13
description: |
  Skill for Instance P11: Glyph Transition Rules with Reuse
---

# Skill for Instance P11: Glyph Transition Rules with Reuse

## Glyph g1
**Rule**:  
- If the clicked cell is **1**, [reuse skill: cell-toggle | when: clicked cell is 1 | provides: toggle self].  
- If the clicked cell is **0**, [reuse skill: cell-toggle | when: clicked cell is 0 | provides: toggle self] and toggle the **cell directly below** (if in bounds).  

**Evidence**:  
- Clicking **B (g1, value 1)** toggled **B** from 1 → 0 (Trajectory H13, step 3).  
- Clicking **F (g1, value 0)** toggled **F** (0 → 1) and **I** (0 → 1) (Trajectory H13, step 6).  

**Unresolved Case**:  
- No observation for g1 when clicked on a **0** in a position where the cell below is out of bounds (e.g., row 3).  

---

## Glyph g2
**Rule**:  
- [reuse skill: cell-toggle | when: any value | provides: toggle self] regardless of its value (0 or 1).  

**Evidence**:  
- Clicking **C (g2, value 1)** toggled **C** from 1 → 0 (Trajectory H13, step 2).  
- Clicking **C (g2, value 0)** toggled **C** from 0 → 1 (Trajectory H13, step 4).  
- Clicking **E (g2, value 0)** toggled **E** from 0 → 1 (Trajectory H13, step 5).  

**Unresolved Case**:  
- No observation for g2 when clicked on a **0** and neighboring cells (e.g., whether it affects adjacent cells).  

---

## Glyph g3
**Rule**:  
- If the clicked cell is **1**, [reuse skill: cell-toggle | when: clicked cell is 1 | provides: toggle self] and toggle the **cell directly to the right** (if in bounds).  
- If the clicked cell is **0**, the effect is **unknown** (not observed in this trajectory).  

**Evidence**:  
- Clicking **A (g3, value 1)** toggled **A** (1 → 0) and **B** (0 → 1) (Trajectory H13, step 1).  
- Clicking **H (g3, value 1)** toggled **H** (1 → 0) and **I** (1 → 0) (Trajectory H13, step 7).  

**Unresolved Case**:  
- No observation for g3 when clicked on a **0** (e.g., whether it affects itself or other cells).  

---

## Application Procedure
1. **Check the value** of the clicked cell before the click (0 or 1).  
2. **Apply the glyph-specific rule** based on the value:  
   - For **g1**: Use [reuse skill: cell-toggle] to toggle self if 1; use [reuse skill: cell-toggle] to toggle self and cell below (if in bounds) if 0.  
   - For **g2**: Use [reuse skill: cell-toggle] to always toggle self.  
   - For **g3**: Use [reuse skill: cell-toggle] to toggle self and cell to the right (if in bounds) if 1.  
3. **Clip changes at board boundaries** (e.g., do not affect cells outside the grid).  
4. **Do not trigger chained clicks** (apply changes simultaneously based on the original board state).  

**Note**: Rules are inferred from Trajectory H13. Unobserved cases (e.g., g1/g3 on 0, g2 on 0 with neighbor effects) remain unresolved.
