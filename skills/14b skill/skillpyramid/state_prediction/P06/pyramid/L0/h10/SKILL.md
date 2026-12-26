---
name: state-prediction-p06-h10
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Supporting Evidence**:  
- Clicking **E (g1)** (value 1) flipped itself and its right neighbor **F** (from 1 → 0).  
- Clicking **I (g1)** (value 1) flipped itself and its left neighbor **H** (from 1 → 0).  
- Clicking **G (g1)** (value 1) flipped itself and its right neighbor **H** (from 1 → 0).  

**Rule**:  
When a **g1** cell is clicked and its value is **1**, it flips itself and the **right neighbor** (if it exists). If the right neighbor is out of bounds (e.g., on the right edge), it flips the **left neighbor** instead.  

**Application Procedure**:  
1. Check the value of the clicked **g1** cell.  
2. If the value is **1**:  
   - Flip the cell itself.  
   - Flip the **right neighbor** if it exists; otherwise, flip the **left neighbor**.  
3. If the value is **0**, no changes occur (not observed in this trajectory).  

#### **Glyph g2**  
**Supporting Evidence**:  
- Clicking **A (g2)** (value 0) flipped only itself (from 0 → 1).  
- Clicking **H (g2)** (value 1) flipped itself and its **up** and **left** neighbors (from 1 → 0, and 0 → 1 for E and G).  

**Rule**:  
When a **g2** cell is clicked:  
- If the value is **0**, flip only the cell itself.  
- If the value is **1**, flip the cell itself and its **up** and **left** neighbors (if they exist).  

**Application Procedure**:  
1. Check the value of the clicked **g2** cell.  
2. If the value is **0**:  
   - Flip the cell itself.  
3. If the value is **1**:  
   - Flip the cell itself.  
   - Flip the **up neighbor** (if it exists).  
   - Flip the **left neighbor** (if it exists).  

#### **Glyph g3**  
**Supporting Evidence**:  
- Clicking **B (g3)** (value 0) caused **no changes** to the board.  

**Rule**:  
When a **g3** cell is clicked and its value is **0**, **no changes** occur.  
- The effect of clicking a **g3** cell with value **1** is **not observed** in this trajectory and cannot be determined from the provided data.  

**Application Procedure**:  
1. Check the value of the clicked **g3** cell.  
2. If the value is **0**:  
   - No changes occur.  
3. If the value is **1**:  
   - **Insufficient data** to determine the effect.  

---

### **Unresolved Cases**  
- **g3** when clicked on **1**: No observations in the trajectory to infer the rule.  
- **g1** when clicked on **0**: Not observed in this trajectory.  

### **Citations**  
- Trajectory **H10** provides all observations for **g1**, **g2**, and **g3** (except g3 on 1).  
- The rule for **g1** is inferred from steps 3, 5, and 6.  
- The rule for **g2** is inferred from steps 1 and 2.  
- The rule for **g3** is inferred from step 4.
