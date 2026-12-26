---
name: state-prediction-p06-h07
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### Glyph g1  
**Rule**: When a g1 cell is clicked and its value is **0**, toggle the cell itself, the cell to the **right**, and the cell **below**. Out-of-bound cells are ignored.  
**Evidence**:  
- **Step 1**: Clicking E (g1, 0) toggled E (itself), F (right), and H (below).  
- **Step 2**: Clicking G (g1, 0) toggled G (itself) and H (right). Below G is out-of-bounds.  
- **Step 4**: Clicking I (g1, 0) toggled I (itself). Right and below are out-of-bounds.  
**Unresolved**: Behavior when g1 is clicked on **1** is not observed in this trajectory.  

#### Glyph g2  
**Rule**: When a g2 cell is clicked and its value is **1**, toggle the cell itself and the cell to the **left**.  
**Evidence**:  
- **Step 3**: Clicking C (g2, 1) toggled C (itself) and B (left).  
**Unresolved**: Behavior when g2 is clicked on **0** is not observed in this trajectory.  

#### Glyph g3  
**Rule**: No observations of clicks on g3 cells in this trajectory. Rules for g3 are **untested**.  

---

### Application Procedure  
1. **For g1**:  
   - If the clicked cell is **0**, toggle itself, its right neighbor, and its below neighbor.  
   - Example: Clicking E (row 2, column 2) toggles E, F (right), and H (below).  

2. **For g2**:  
   - If the clicked cell is **1**, toggle itself and its left neighbor.  
   - Example: Clicking C (row 1, column 3) toggles C and B (left).  

3. **For g3**:  
   - No rules can be inferred from this trajectory. Further observations are required.  

**Note**: Rules apply simultaneously using the original board state. Changes are clipped at board boundaries. Chained clicks are not triggered.
