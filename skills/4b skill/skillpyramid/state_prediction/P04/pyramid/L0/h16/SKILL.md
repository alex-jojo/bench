---
name: state-prediction-p04-h16
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** toggles its value (0 ↔ 1).  
- **Applicability**: Applies to any cell with glyph g1, regardless of its original value (0 or 1).  
- **Evidence**:  
  - Clicking **I** (g1, value 0 → 1).  
  - Clicking **G** (g1, value 0 → 1).  
  - Clicking **F** (g2, value 0 → 1) is unrelated to g1.  
- **Neighbor Effects**: No neighbors are affected (stencil is "self").  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** toggles its value (0 ↔ 1).  
- **Applicability**: Applies to any cell with glyph g2, regardless of its original value (0 or 1).  
- **Evidence**:  
  - Clicking **B** (g2, value 1 → 0).  
  - Clicking **F** (g2, value 0 → 1).  
- **Neighbor Effects**: No neighbors are affected (stencil is "self").  

#### **Glyph g3**
- **Rule**: **Uncertain**. No recorded clicks on g3 cells in the trajectory.  
- **Evidence**:  
  - Initial state: A, C, E are g3 (values 0).  
  - Goal requires A=1, C=1, E=0.  
  - No clicks on g3 cells in the trajectory.  
- **Unresolved Cases**:  
  - Rules for g3 are not determined from the given data.  
  - Possible scenarios:  
    1. **Same as g1/g2**: Toggles the cell value.  
    2. **Different**: May affect neighbors based on stencil (e.g., "down_right").  
  - **Unverified**: No observations to confirm or refute.  

---

### **Application Procedure**
1. **For g1 and g2**:  
   - Click a cell with the respective glyph.  
   - The cell’s value toggles (0 ↔ 1).  
   - No neighbors are modified.  

2. **For g3**:  
   - **No data**: Rules cannot be inferred from the provided trajectory.  
   - **Assumption**: If the environment’s rules are consistent, g3 may behave similarly to g1/g2.  
   - **Test**: If a g3 cell is clicked, observe its value and neighbors to determine the rule.  

---

### **Supporting Evidence**
- **Trajectory H16**:  
  - Clicks on g1 and g2 cells result in value toggling.  
  - No changes to neighbors for g1/g2.  
- **Initial/Goal States**:  
  - g3 cells (A, C, E) are 0 in initial state, but no clicks on them.  
  - Goal requires A=1, C=1, E=0.  

### **Unresolved Cases**
- **g3 Rules**: No observations in the trajectory to determine the behavior.  
- **Alternative Explanations**:  
  - g3 may affect neighbors (e.g., "down_right" stencil).  
  - Rules may depend on the cell’s position (e.g., corner, edge).  

This skill applies to the given instance, with uncertainties noted for g3.
