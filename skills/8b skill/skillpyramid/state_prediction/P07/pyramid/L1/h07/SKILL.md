---
name: state-prediction-p07-h07
description: |
  Skill for Instance P07 with reuse of basic flip operation
---

### Skill for Instance P07

#### **Glyph Transition Rules**

**g1**  
- **Rule**: [reuse skill: state-prediction-p07-basic-flip | when: clicked cell is g1 | provides: flip the cell]  
- **Evidence**:  
  - Clicking **I** (g1, 0) → I becomes 1 (step 3).  
  - Clicking **G** (g1, 0) → G becomes 1 (step 5).  
- **Application**: Delegate to basic-flip skill for cell toggling.  

**g2**  
- **Rule**: [reuse skill: state-prediction-p07-basic-flip | when: clicked cell is g2 | provides: flip the cell]  
- **Evidence**:  
  - Clicking **F** (g2, 0) → F becomes 1 (step 1).  
- **Application**: Delegate to basic-flip skill for cell toggling.  

**g3**  
- **Rule**: Clicking a g3 cell **flips its value** and **flips its left neighbor** (if it exists).  
- **Evidence**:  
  - Clicking **B** (g3, 1) → B becomes 0 and **A** (left neighbor) becomes 1 (step 2).  
  - Clicking **E** (g3, 0) → E becomes 1 and **D** (left neighbor) becomes 1 (step 4).  
- **Application**: Flip the clicked g3 cell and its left neighbor (if within bounds).  

---

#### **Unresolved Cases**  
1. **Boundary Behavior for g3**:  
   - If a g3 cell is on the leftmost column (e.g., **A**), clicking it would flip only itself (no left neighbor). However, **A** is g2, not g3, so this case is not tested.  
2. **Neighbor Interaction Complexity**:  
   - The rules assume neighbor flips are deterministic, but no evidence exists for scenarios where multiple neighbors are affected or where neighbor values differ (e.g., clicked=0, neighbor=1).  

---

#### **Application Procedure**  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Apply the glyph-specific rule**:  
   - For **g1** or **g2**: [reuse skill: state-prediction-p07-basic-flip | when: g1/g2 | provides: flip the cell]  
   - For **g3**: Flip the clicked cell and its left neighbor (if within bounds).  
3. **Simultaneously update all affected cells** using the original board state.  
4. **Clip boundary conditions**: Neighbors outside the board are ignored.  

---

#### **Example Prediction**  
**Scenario**: Clicking **B** (g3, 1) on a board where **A** = 0.  
- **Result**: B becomes 0, A becomes 1.  

**Scenario**: Clicking **E** (g3, 0) on a board where **D** = 1.  
- **Result**: E becomes 1, D becomes 0.  

**Scenario**: Clicking **A** (g2, 0).  
- **Result**: A becomes 1.
