---
name: state-prediction-p10-h03
description: |
  Skill for Glyph Transitions with Reused Toggle Operation
---

### Skill for Glyph Transitions with Reused Toggle Operation

#### **g1 (Glyph "g1")**
- **Rule**: Clicking a g1 cell toggles its value using the shared toggle operation.  
- **Evidence**:  
  - **Step 1**: Clicking H (g1, 0) changes H from 0 → 1.  
  - **Step 5**: Clicking B (g1, 1) changes B from 1 → 0.  
  - **Step 3**: Clicking D (g1, 0) changes D from 0 → 1.  
  - **Step 7**: Clicking G (g1, 1) changes G from 1 → 0.  
  - **Observation**: All g1 clicks toggle the cell itself, regardless of its pre-click state.  
- **Applicability**: Always applies to g1 cells.  
- **Unresolved**: No evidence of adjacent cell changes for g1.  

---

#### **g2 (Glyph "g2")**
- **Rule**: Clicking a g2 cell toggles its value using the shared toggle operation.  
- **Evidence**:  
  - **Step 2**: Clicking G (g2, 0) changes G from 0 → 1.  
  - **Step 7**: Clicking G (g2, 1) changes G from 1 → 0.  
  - **Observation**: All g2 clicks toggle the cell itself, regardless of its pre-click state.  
- **Applicability**: Always applies to g2 cells.  
- **Unresolved**: No evidence of adjacent cell changes for g2.  

---

#### **g3 (Glyph "g3")**
- **Rule**: Clicking a g3 cell toggles its value using the shared toggle operation and adjacent cells (up, down, left, right).  
- **Evidence**:  
  - **Step 4**: Clicking C (g3, 0) toggles B, C, and D.  
    - **Before**: B=0, C=0, D=0 → **After**: B=1, C=1, D=1.  
    - **Adjacency**: C (row 1, column 3) is adjacent to B (left) and F (down). D (row 2, column 1) is not adjacent to C.  
    - **Discrepancy**: D is not adjacent to C, yet it toggles. This suggests the rule may involve additional logic (e.g., row/column toggling or boundary effects).  
  - **Step 6**: Clicking I (g3, 0) changes I from 0 → 1.  
- **Applicability**: Applies to g3 cells, but adjacent cell toggling is inconsistent (e.g., D in step 4).  
- **Unresolved**: The exact mechanism for adjacent cell toggling in g3 is unclear.  

---

### **Application Procedure**
1. **For g1/g2**: [reuse skill: toggle-cell-value | when: cell is g1 or g2 | provides: toggle cell]  
2. **For g3**:  
   - [reuse skill: toggle-cell-value | when: cell is g3 | provides: toggle cell]  
   - Toggle adjacent cells (up, down, left, right) based on pre-click state.  
3. **Boundary Handling**: If a cell is at the edge (e.g., A, I, G), adjacent cells are limited to available positions.  
4. **Simultaneous Updates**: All changes are applied based on the pre-click board state.  

### **Unresolved Cases**
- **g3 Adjacency**: Step 4 shows D (non-adjacent to C) toggling, suggesting the rule may involve row/column toggling or other patterns.  
- **Chained Effects**: No evidence of chained clicks (e.g., one click affecting another click’s outcome).
