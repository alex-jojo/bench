---
name: state-prediction-p10-h12
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with reused toggle operation
---

### Skill for Transition Rules of Glyphs g1, g2, g3 with Reused Toggle Operation

#### **Glyph g1 (g1)**  
**Rule:** Clicking a g1 cell toggles itself.  
**Evidence:**  
- Clicking H (g1, 0) → H changes from 0 to 1 (toggled itself).  
- Clicking D (g1, 0) → D changes from 0 to 1 (toggled itself).  
- Clicking H (g1, 1) → H changes from 1 to 0 (toggled itself).  
- Clicking B (g1, 0) → B changes from 0 to 1 (toggled itself).  
**Applicability:** Applies to all g1 cells, regardless of their state before the click.  
**Unresolved:** The problem statement suggests transitions depend on the cell's state, but g1's rule appears to toggle itself unconditionally. This may indicate a special case or an oversight in the evidence.

---

#### **Glyph g2 (g2)**  
**Rule:** Clicking a g2 cell toggles itself and adjacent cells.  
**Evidence:**  
- Clicking F (g2, 0) → F changes from 0 to 1, and H (adjacent) changes from 0 to 1.  
- Clicking F (g2, 1) → F changes from 1 to 0, and H (adjacent) changes from 1 to 0.  
**Applicability:** Applies to all g2 cells.  
**Unresolved:** The rule assumes adjacency includes cells to the left, right, up, and down. However, the evidence only shows toggling of H (left and up) for F. Further steps may clarify if other directions are involved.

---

#### **Glyph g3 (g3)**  
**Rule:** Clicking a g3 cell toggles itself and adjacent cells.  
**Evidence:**  
- Clicking I (g3, 0) → I changes from 0 to 1, and F (adjacent) changes from 0 to 1.  
- Clicking I (g3, 1) → I changes from 1 to 0, and F (adjacent) changes from 1 to 0.  
**Applicability:** Applies to all g3 cells.  
**Unresolved:** The rule assumes adjacency includes cells to the left and up (for I). The evidence does not confirm toggling of other adjacent cells (e.g., H).

---

### Application Procedure  
1. **For g1:**  
   [reuse skill: toggle-cell-value | when: clicking g1 cell | provides: toggle cell]  
   No additional neighbor toggling required.  

2. **For g2:**  
   [reuse skill: toggle-cell-value | when: clicking g2 cell | provides: toggle cell]  
   Toggle adjacent cells (left, right, up, down) as per boundary conditions.  

3. **For g3:**  
   [reuse skill: toggle-cell-value | when: clicking g3 cell | provides: toggle cell]  
   Toggle adjacent cells (left, up) as per boundary conditions.  

**Note:** Boundary conditions (e.g., edges of the board) are clipped, and changes are applied simultaneously using the original board state. Unresolved cases (e.g., g1's state-dependent behavior) require further evidence.
