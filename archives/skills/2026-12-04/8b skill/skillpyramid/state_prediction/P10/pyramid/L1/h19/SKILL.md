---
name: state-prediction-p10-h19
description: |
  Skill: Toggle the Clicked Button with Reusable Core Operation
---

### Skill: Toggle the Clicked Button

#### **Glyph g1 (Buttons B, D, H)**
- **Rule**: Clicking a g1 button toggles its own state (0 ↔ 1).  
- **Evidence**:  
  - **Step 1**: Clicking B (g1, 0) → B changes from 0 to 1.  
  - **Step 4**: Clicking D (g1, 1) → D changes from 1 to 0.  
  - **Step 5**: Clicking B (g1, 1) → B changes from 1 to 0.  
  - **Observation**: No neighboring cells are affected; only the clicked button toggles.  

#### **Glyph g2 (Buttons E, F, G)**
- **Rule**: Clicking a g2 button toggles its own state (0 ↔ 1).  
- **Evidence**:  
  - **Step 3**: Clicking G (g2, 0) → G changes from 0 to 1.  

#### **Glyph g3 (Buttons A, C, I)**
- **Rule**: Clicking a g3 button toggles its own state (0 ↔ 1).  
- **Evidence**:  
  - **Step 2**: Clicking A (g3, 0) → A changes from 0 to 1.  
  - **Step 6**: Clicking C (g3, 1) → C changes from 1 to 0.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked button (g1, g2, or g3).  
2. **Check its current state** (0 or 1).  
3. [reuse skill: toggle-cell-value | when: clicked cell is toggled | provides: toggle cell value]  
4. **No neighboring cells are modified** in this rule.  

### **Unresolved Cases**
- **Neighbor Effects**: The problem mentions that same-glyph clicks may affect neighbors differently based on state, but this trajectory does not provide evidence for such behavior.  
- **Boundary Conditions**: The rule assumes no clipping or edge effects, as no boundary clicks were tested in the trajectory.  

This skill applies to all boards and goals, as the rules are derived from consistent observations.
