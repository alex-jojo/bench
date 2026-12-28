---
name: state-prediction-p04-h10
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**:  
- **Clicking a g1 cell (regardless of its original value)** flips the cell itself.  
- **No changes to neighboring cells**.  

**g2**:  
- **When clicked is 1 (original value 1)**:  
  - The cell flips from 1 → 0.  
  - **No changes to neighboring cells**.  
- **When clicked is 0 (original value 0)**:  
  - The cell flips from 0 → 1.  
  - **Neighbors are flipped if their original value is 1** (1 → 0).  

**g3**:  
- **When clicked is 1 (original value 1)**:  
  - The cell flips from 1 → 0.  
  - **Left neighbor (if exists)**:  
    - If original value is 0 → 1.  
    - If original value is 1 → 1.  
  - **Down neighbor (if exists)**:  
    - If original value is 0 → 1.  
    - If original value is 1 → 1.  
- **When clicked is 0 (original value 0)**:  
  - The cell flips from 0 → 1.  
  - **Left neighbor (if exists)**:  
    - If original value is 1 → 0.  
    - If original value is 0 → 0.  
  - **Down neighbor (if exists)**:  
    - If original value is 1 → 0.  
    - If original value is 0 → 0.  

---

#### **Supporting Evidence**

**g1**:  
- **Step 2**: Clicking I (g1, original 0) flips it to 1. No neighbors are affected.  
- **Step 5**: Clicking A (g3, original 1) flips it to 0. No g1 cells are involved in this step.  
- **Step 6**: Clicking E (g3, original 1) flips it to 0. No g1 cells are involved.  

**g2**:  
- **Step 1**: Clicking H (g2, original 1) flips it to 0. No neighbors are affected.  
- **Step 4**: Clicking H (g2, original 0) flips it to 1. Neighbor I (original 1) becomes 0. Neighbor G (original 1) remains 1.  
- **Step 5**: Clicking A (g3, original 1) flips it to 0. No g2 cells are involved.  

**g3**:  
- **Step 3**: Clicking C (g3, original 1) flips it to 0. Neighbor B (original 0) becomes 1. Neighbor D (original 1) remains 1.  
- **Step 6**: Clicking E (g3, original 1) flips it to 0. Neighbors D (original 1), F (original 1), and B (original 1) remain unchanged.  
- **Step 5**: Clicking A (g3, original 1) flips it to 0. Neighbor B (original 1) remains 1. Neighbor D (original 1) remains 1.  

---

#### **Application Procedure**

1. **Identify the glyph of the clicked cell** (e.g., g1, g2, g3).  
2. **Check the original value of the clicked cell** (0 or 1).  
3. **Apply the rule for the glyph and the clicked cell's value**:  
   - For **g1**: Flip the cell itself. No neighbors are affected.  
   - For **g2**:  
     - If clicked is 1 → Flip the cell. No neighbors are affected.  
     - If clicked is 0 → Flip the cell. Flip neighbors with original value 1 to 0.  
   - For **g3**:  
     - If clicked is 1 → Flip the cell. Flip left and down neighbors (if they exist) based on their original values:  
       - Left neighbor 0 → 1; Left neighbor 1 → 1.  
       - Down neighbor 0 → 1; Down neighbor 1 → 1.  
     - If clicked is 0 → Flip the cell. Flip left and down neighbors (if they exist) based on their original values:  
       - Left neighbor 1 → 0; Left neighbor 0 → 0.  
       - Down neighbor 1 → 0; Down neighbor 0 → 0.  
4. **Apply all changes simultaneously** using the original board state.  
5. **Clip at board boundaries** and **do not trigger chained clicks**.  

---

#### **Unresolved Cases**

- **g2** rules for neighbors when clicked is 0 are not fully confirmed due to limited observations.  
- **g3** rules for neighbors when clicked is 0 may require additional steps to validate.  
- **g1** rules are based on limited data, but consistent with observed behavior.  

This skill is derived from the provided trajectory and applies to the instance described.
