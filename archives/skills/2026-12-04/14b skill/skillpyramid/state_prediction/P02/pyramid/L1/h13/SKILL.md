---
name: state-prediction-p02-h13
description: |
  Provisional Skill for Instance P02 using shared glyph-state logic
---

# Provisional Skill for Instance P02

## Glyph g1  
**Observed Behavior:**  
- Clicking a cell with glyph `g1` that is **1** toggles the cell itself.  
  - *Evidence:* In trajectory H13, clicking H (g1, value 1) changed H from 1 → 0. No other instances of g1 clicks observed.  

**Unresolved Cases:**  
- No evidence for how `g1` behaves when clicked on a **0**.  

---

## Glyph g2  
**Observed Behavior:**  
- Clicking a cell with glyph `g2` toggles the cell itself, regardless of its value (0 or 1).  
  - *Evidence:*  
    - Clicking E (g2, value 0) toggled E from 0 → 1 (step 3 of H13).  
    - Clicking E (g2, value 1) toggled E from 1 → 0 (step 6 of H13).  

**Unresolved Cases:**  
- No evidence for how `g2` affects neighboring cells.  

---

## Glyph g3  
**Observed Behavior:**  
- Clicking a cell with glyph `g3` that is **1** toggles the cell itself and its **right neighbor**.  
  - *Evidence:*  
    - Clicking G (g3, value 1) toggled G (1 → 0) and H (0 → 1) (step 1 of H13).  
    - Clicking B (g3, value 1) toggled B (1 → 0) and C (0 → 1) (step 3 of H13).  
- Clicking a cell with glyph `g3` that is **0** toggles the cell itself.  
  - *Evidence:* Clicking G (g3, value 0) toggled G (0 → 1) (step 2 of H13).  

**Unresolved Cases:**  
- No evidence for how `g3` behaves when clicked on a **0** at board boundaries (e.g., rightmost column).  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value** (0 or 1) **before** the click.  
3. [reuse skill: glyph-state-conditional-toggle | when: glyph-specific neighbor effects needed | provides: conditional toggles based on pre-click value]  
4. **Clip changes at board boundaries** (e.g., no right neighbor for rightmost column).  
5. **Apply all changes simultaneously** using the original board state.  

**Note:** Rules for g1 and g3 when clicked on **0** are **untested** in this trajectory.
