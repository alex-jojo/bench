---
name: state-prediction-p03-h13
description: |
  Applies toggle-cell to clicked glyph, retaining neighbor-agnostic behavior using a reusable atomic operation
---

### Skill Output

#### **Glyph g1 Transition Rule**
- **Rule**: Clicking a g1 cell toggles its value (0 → 1 or 1 → 0).  
- **Evidence**: Clicking button **B** (g1, value 0) in step 4 changed it from 0 to 1. No neighbor changes observed.  
- **Applicability**: Applies to all g1 cells.  
- **Unresolved**: No evidence of neighbor interactions for g1.  

#### **Glyph g2 Transition Rule**
- **Rule**: Clicking a g2 cell toggles its value (0 → 1 or 1 → 0).  
- **Evidence**: Clicking button **A** (g2, value 1) in step 6 changed it from 1 to 0. No neighbor changes observed.  
- **Applicability**: Applies to all g2 cells.  
- **Unresolved**: No evidence of neighbor interactions for g2.  

#### **Glyph g3 Transition Rule**
- **Rule**: Clicking a g3 cell toggles its value (0 → 1 or 1 → 0).  
- **Evidence**: Clicking buttons **D**, **E**, **G**, and **D** (g3) in steps 1, 2, 3, and 5 toggled their values. No neighbor changes observed.  
- **Applicability**: Applies to all g3 cells.  
- **Unresolved**: No evidence of neighbor interactions for g3.  

---

### **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the clicked button (e.g., g1, g2, or g3).  
2. **Trigger Toggle**: [reuse skill: toggle-cell | when: glyph identified | provides: cell toggle]  
3. **Boundary Handling**: If the cell is at the board edge, only the cell itself is affected (no out-of-bounds neighbors).  
4. **Simultaneous Updates**: Apply changes to all cells based on the original board state before the click.  

### **Unresolved Cases**
- **Neighbor Interactions**: The rules do not account for neighbor effects, as no observed steps demonstrated such behavior. This remains an untested possibility.  
- **Boundary Effects**: While boundaries are clipped, the rules assume no additional behavior for edge cells beyond the cell itself.
