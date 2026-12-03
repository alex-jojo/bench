---
name: state-prediction-p10-h09
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3 with cell toggling
---

### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Buttons B, D, H)**
- **Rule**: Clicking a g1 cell toggles its value (0 → 1 or 1 → 0) via [reuse skill: toggle-cell-value | when: g1 click | provides: value flip].  
  - **Evidence**: In trajectory H09, clicking button **B** (g1, initially 0) changed it to 1. No neighboring cells were altered in this step.  
  - **Unresolved**: The rule for g1 when the cell is 1 (e.g., toggling neighbors) is untested.  

#### **Glyph g2 (Buttons E, F, G)**
- **Rule**: Clicking a g2 cell toggles its value via [reuse skill: toggle-cell-value | when: g2 click | provides: value flip].  
  - **Evidence**:  
    - Clicking **E** (g2, initially 1) changed it to 0.  
    - Clicking **F** (g2, initially 1) changed it to 0.  
  - **Unresolved**: The rule for g2 when the cell is 0 (e.g., toggling neighbors) is untested.  

#### **Glyph g3 (Buttons A, C, I)**
- **Rule**: Clicking a g3 cell toggles its value via [reuse skill: toggle-cell-value | when: g3 click | provides: value flip].  
  - **Evidence**: Clicking **I** (g3, initially 1) changed it to 0.  
  - **Unresolved**: The rule for g3 when the cell is 0 (e.g., toggling neighbors) is untested.  

---

### **Application Procedure**
1. **Click a cell**: Use [reuse skill: toggle-cell-value | when: cell click | provides: value flip] to toggle its value (0 ↔ 1).  
2. **Neighbor Effects**: No evidence of neighboring cell toggling in the provided trajectory.  
3. **Boundary Handling**: Clip at board boundaries (no effect on cells outside the grid).  

---

### **Unresolved Cases**
- **Neighbor Toggling**: The rules for toggling adjacent cells (if any) remain undetermined due to insufficient data.  
- **State-Dependent Rules**: For glyphs, the effect of clicking a 0 vs. 1 (e.g., toggling neighbors) is not tested in this trajectory.  

This skill applies to the given instance and adheres to the observed transitions, but further experiments are needed to confirm neighbor-dependent rules.
