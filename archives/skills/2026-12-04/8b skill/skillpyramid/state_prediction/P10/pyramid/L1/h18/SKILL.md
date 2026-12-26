---
name: state-prediction-p10-h18
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, g3 with Cell Toggle Base
---

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**: [reuse skill: toggle-cell-value | when: g1 cell clicked | provides: cell toggle]  
Toggle the clicked g1 cell and the cell to the right **if not on the left edge**. If on the left edge, toggle only the cell.  
**Evidence**:  
- Step 2: Clicking D (g1, 1) on the left edge toggles only D.  
- Step 5: Clicking B (g1, 1) in column 2 toggles B and C (right neighbor).  
**Unresolved**: Rules for g1 when the cell is 0 are not observed in the trajectory.  

---

## Glyph g2
**Rule**: [reuse skill: toggle-cell-value | when: g2 cell clicked | provides: cell toggle]  
Toggle the clicked g2 cell and the cell to the right **if not on the right edge**. If on the right edge, toggle only the cell.  
**Evidence**:  
- Step 1: Clicking E (g2, 1) in column 2 toggles E and F (right neighbor).  
- Step 4: Clicking F (g2, 1) on the right edge toggles only F.  
**Unresolved**: Rules for g2 when the cell is 0 are not observed in the trajectory.  

---

## Glyph g3
**Rule**: [reuse skill: toggle-cell-value | when: g3 cell clicked | provides: cell toggle]  
Toggle the clicked g3 cell and the cell to the left **if not on the right edge**. If on the right edge, toggle only the cell.  
**Evidence**:  
- Step 3: Clicking C (g3, 0) in column 2 toggles B (left neighbor) and C.  
**Unresolved**: Rules for g3 when the cell is 1 are not observed in the trajectory.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original state** (0 or 1) of the clicked cell.  
3. **Determine the cell's position** (edge or interior) and:  
   - Use [reuse skill: toggle-cell-value | when: cell clicked | provides: cell toggle] for the base toggle  
   - Apply glyph-specific neighbor toggling rules:  
     - **g1**: Toggle right neighbor (if not on left edge)  
     - **g2**: Toggle right neighbor (if not on right edge)  
     - **g3**: Toggle left neighbor (if not on right edge)  
4. **Apply changes** simultaneously using the original board state.  

**Note**: Rules for glyphs when the cell is 0 (except g3) are not fully validated due to lack of observed transitions.
