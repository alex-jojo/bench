---
name: state-prediction-p06-h10
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1**
- **Rule when clicked is 0**:  
  - The clicked cell is flipped (0 → 1).  
  - The **up neighbor** is flipped if it is 1 (1 → 0).  
  - The **down neighbor** is unchanged if it is 0 (0 → 0).  
  - **Neighbor_table_00_01_10_11** for g1, clicked 0:  
    - (0, 0): 0  
    - (0, 1): 0  
    - (1, 0): ? (Unobserved)  
    - (1, 1): ? (Unobserved)  
  - **Applicability**: Confirmed in step 3 (clicking E, g1, 0) and step 5 (clicking I, g1, 0).  
  - **Unresolved**: No evidence for (1, 0) or (1, 1) scenarios.

- **Rule when clicked is 1**:  
  - The clicked cell is flipped (1 → 0).  
  - **Neighbors** remain unchanged.  
  - **Neighbor_table_00_01_10_11** for g1, clicked 1:  
    - (0, 0): 0  
    - (0, 1): 1  
    - (1, 0): 0  
    - (1, 1): 1  
  - **Applicability**: No observed examples for this case.  

---

#### **Glyph g2**
- **Rule when clicked is 0**:  
  - The clicked cell is flipped (0 → 1).  
  - **Neighbors** (right and down) are unchanged.  
  - **Neighbor_table_00_01_10_11** for g2, clicked 0:  
    - (0, 0): 0  
    - (0, 1): 1  
    - (1, 0): ? (Unobserved)  
    - (1, 1): ? (Unobserved)  
  - **Applicability**: Confirmed in step 1 (clicking A, g2, 0).  

- **Rule when clicked is 1**:  
  - The clicked cell is flipped (1 → 0).  
  - **Up and left neighbors** are flipped:  
    - If neighbor is 0 → 1  
    - If neighbor is 1 → 0  
  - **Neighbor_table_00_01_10_11** for g2, clicked 1:  
    - (0, 0): 1  
    - (0, 1): 0  
    - (1, 0): 0  
    - (1, 1): 1  
  - **Applicability**: Confirmed in step 2 (clicking H, g2, 1).  

---

#### **Glyph g3**
- **Rule when clicked is 1**:  
  - The clicked cell is flipped (1 → 0).  
  - **Neighbors** remain unchanged.  
  - **Neighbor_table_00_01_10_11** for g3, clicked 1:  
    - (0, 0): 0  
    - (0, 1): 1  
    - (1, 0): 0  
    - (1, 1): 1  
  - **Applicability**: Confirmed in step 4 (clicking B, g3, 1).  
  - **Unresolved**: No evidence for clicked 0 scenarios.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** before the click (0 or 1).  
3. **Apply the rule** for the glyph and the cell's value:  
   - For **g1**:  
     - If clicked is 0: Flip the cell and up neighbor (if 1).  
     - If clicked is 1: Flip the cell, neighbors unchanged.  
   - For **g2**:  
     - If clicked is 0: Flip the cell, neighbors unchanged.  
     - If clicked is 1: Flip the cell and up/left neighbors (flip based on their values).  
   - For **g3**:  
     - If clicked is 1: Flip the cell, neighbors unchanged.  
4. **Update all cells** simultaneously using the original board state.  
5. **Clip at boundaries** and apply rules independently.  

### **Unresolved Cases**
- **g1** and **g3** have incomplete neighbor_table entries for some (clicked, neighbor) pairs.  
- **g2** and **g3** lack evidence for clicked 0 scenarios.  
- Rules for **g1** when clicked is 1 are untested.  

This skill is grounded in the observed transitions and applies to the given instance. Further testing is required to confirm untested cases.
