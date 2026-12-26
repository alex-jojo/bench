---
name: state-prediction-p07-h11
description: |
  Skill for Instance P07
---

### Skill for Instance P07

#### **Glyph g1 Rules**  
- **Action**: Clicking a **g1** cell **always flips the clicked cell** (0→1 or 1→0).  
- **Neighbors**: No neighboring cells are affected.  
- **Evidence**:  
  - Clicking **G** (g1, 0) flipped it to 1 (Trajectory H11 Step 1).  
  - Clicking **C** (g1, 1) flipped it to 0 (Trajectory H11 Step 3).  
  - Clicking **I** (g1, 0) flipped it to 1 (Trajectory H11 Step 4).  

---

#### **Glyph g2 Rules**  
- **Action**:  
  - If the **clicked cell is 0**, flip the clicked cell and its **right neighbor**.  
  - If the **clicked cell is 1**, flip the clicked cell only.  
- **Neighbors**:  
  - Right neighbor is affected only when the clicked cell is 0.  
- **Evidence**:  
  - Clicking **A** (g2, 1) flipped it to 0 (Trajectory H11 Step 5).  
  - Clicking **H** (g2, 0) flipped it to 1 and its right neighbor **I** from 1 to 0 (Trajectory H11 Step 6).  

---

#### **Glyph g3 Rules**  
- **Action**:  
  - If the **clicked cell is 0**, flip the clicked cell and its **up neighbor**.  
  - If the **clicked cell is 1**, flip the clicked cell and its **left neighbor**.  
- **Neighbors**:  
  - Up or left neighbor is affected only if they exist (i.e., not at board boundaries).  
- **Evidence**:  
  - Clicking **D** (g3, 1) flipped it to 0 (no left neighbor, so only D changed) (Trajectory H11 Step 2).  
  - Clicking **E** (g3, 1) flipped it to 0 and its left neighbor **D** from 0 to 1 (Trajectory H11 Step 7).  
  - Clicking **B** (g3, 0) flipped it to 1 and its up neighbor **A** from 0 to 1 (Trajectory H11 Step 8).  

---

#### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the value** of the clicked cell (0 or 1).  
3. **Apply the rule** for that glyph and value:  
   - **g1**: Flip the clicked cell only.  
   - **g2**: Flip the clicked cell and its right neighbor if the clicked cell is 0; flip the clicked cell only if it is 1.  
   - **g3**: Flip the clicked cell and its up neighbor if the clicked cell is 0; flip the clicked cell and its left neighbor if it is 1.  
   - **Boundary Handling**: Ignore non-existent neighbors (e.g., left of column 1, up of row 1).  

---

#### **Unresolved Cases**  
- **g3** when clicked on 0 in the top row (no up neighbor): Only the clicked cell is flipped.  
- **g2** when clicked on 0 in the rightmost column (no right neighbor): Only the clicked cell is flipped.  
- **g3** when clicked on 1 in the leftmost column (no left neighbor): Only the clicked cell is flipped.  

These cases are implied by the rules and observed behavior, but not explicitly tested in the provided trajectory.
