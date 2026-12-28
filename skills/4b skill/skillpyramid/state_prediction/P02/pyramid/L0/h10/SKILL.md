---
name: state-prediction-p02-h10
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0→1, 1→0).  
  - **Neighbors**: The **right neighbor** is flipped based on the combination of the clicked cell's original value and the neighbor's original value.  
  - **Neighbor Table**:  
    - (0, 0) → 1  
    - (0, 1) → 0  
    - (1, 0) → 1  
    - (1, 1) → 0  
  - **Example**: Clicking a g1 cell with value 0 (e.g., F) flips it to 1 and flips the left neighbor (E) from 0→1. Clicking a g1 cell with value 1 (e.g., H) flips it to 0 and flips the right neighbor (I) from 1→0.

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips** (0→1, 1→0).  
  - **Neighbors**: The **right neighbor** is flipped if the clicked cell's original value is 1 and the neighbor's original value is 1.  
  - **Neighbor Table**:  
    - (1, 1) → 0  
    - (0, 1) → 1  
    - (1, 0) → 1  
    - (0, 0) → 0 (not observed in trajectories)  
  - **Example**: Clicking a g2 cell with value 1 (e.g., D) flips it to 0 and flips the right neighbor (E) from 1→0. Clicking a g2 cell with value 0 (e.g., D after first click) leaves the right neighbor (E) unchanged (1→1).

#### **Glyph g3**
- **Rule**: **No observed data** in the trajectories. The glyphs g3 (B, G, I) were not clicked in the recorded attempts.  
  - **Inference**: Based on the initial state and terminal goal, g3 may follow a rule similar to g1 or g2, but this cannot be confirmed due to lack of direct evidence.  
  - **Unresolved**: No transitions involving g3 were observed, so rules cannot be inferred from the provided trajectories.

---

### **Application Procedure**
1. **For g1**:  
   - Click a g1 cell.  
   - Flip the cell itself.  
   - Flip the **right neighbor** based on the neighbor's original value and the clicked cell's original value (using the g1 neighbor table).  

2. **For g2**:  
   - Click a g2 cell.  
   - Flip the cell itself.  
   - Flip the **right neighbor** only if the clicked cell's original value is 1 and the neighbor's original value is 1.  

3. **For g3**:  
   - **No rules can be confirmed** from the provided trajectories. Further clicks on g3 cells are required to infer its behavior.  

---

### **Supported Rules**
- **g1**: Confirmed via steps 2 and 4.  
- **g2**: Confirmed via steps 1 and 3.  
- **g3**: Unresolved due to lack of data.  

### **Unresolved Cases**
- The rules for g3 cannot be determined from the given trajectories.  
- The terminal goal (111000110) may require additional rules for g3 to achieve, but no evidence is provided.
