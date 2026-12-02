---
name: state-prediction-p02-h08
description: |
  Skill: Cell Toggling by Glyph with Reused Toggle Operation
---

### Skill: Cell Toggling by Glyph with Reused Toggle Operation

#### **Glyph-Specific Toggle Rules**
- **Rule**: Clicking a cell with glyph `g1`, `g2`, or `g3` triggers a cell toggle (0 ↔ 1) based on its original value.  
- **Evidence**:  
  - **Step 1**: Clicking `F` (g1, initial state 0) changed it to 1.  
  - **Step 3**: Clicking `F` (g1, initial state 1) changed it to 0.  
  - **Step 2**: Clicking `C` (g2, initial state 1) changed it to 0.  
  - **Step 4**: Clicking `D` (g2, initial state 1) changed it to 0.  
  - **Step 5**: Clicking `B` (g3, initial state 0) changed it to 1.  
  - **Step 6**: Clicking `G` (g3, initial state 0) changed it to 1.  
- **Applicability**: Applies to all g1, g2, and g3 cells.  
- **Unresolved**: Neighbor effects based on original state (0/1) remain undetermined.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Trigger toggle-cell** operation on the clicked cell:  
   ```text
   [reuse skill: toggle-cell | when: glyph is g1/g2/g3 | provides: cell toggle]
   ```  
3. **Apply all changes simultaneously** using the original board state.  

### **Unresolved Cases**
- The problem states that same-glyph clicks may affect neighbors differently based on original state (0/1), but **no evidence exists in this trajectory** to confirm this.  
- The rule for neighbor interactions remains **undetermined** and requires further experimentation.  

### **Terminal Reward**
- The trajectory ends with a terminal reward of 1, confirming the goal state was achieved via the recorded steps.
