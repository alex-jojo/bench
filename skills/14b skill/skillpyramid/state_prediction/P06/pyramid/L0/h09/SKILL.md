---
name: state-prediction-p06-h09
description: |
  Skill for Instance P06
---

### Skill for Instance P06

**Glyph Rules and Application**

#### **g1**
- **Rule**:  
  - **When clicked on 0**: Flip the cell and its right neighbor (if the right neighbor exists). If the cell is in the rightmost column, only the cell itself is flipped.  
  - **When clicked on 1**: Flip the cell only.  
- **Evidence**:  
  - Clicking **I (g1, 0)** flipped only I (column 3, no right neighbor).  
  - Clicking **G (g1, 0)** flipped G and its right neighbor H.  
  - Clicking **I (g1, 1)** flipped only I (terminal step).  

#### **g2**
- **Rule**:  
  - **When clicked on 0**: Flip the cell only.  
  - **When clicked on 1**: Flip the cell and its left neighbor (if the left neighbor exists). If the cell is in the leftmost column, only the cell itself is flipped.  
- **Evidence**:  
  - Clicking **A (g2, 0)** flipped only A (column 1, no left neighbor).  
  - Clicking **C (g2, 1)** flipped C and its left neighbor B.  

#### **g3**
- **Rule**:  
  - **When clicked on 0**: Flip the cell and its right neighbor (if the right neighbor exists). If the cell is in the rightmost column, flip the cell and its left neighbor.  
  - **When clicked on 1**: Flip the cell only.  
- **Evidence**:  
  - Clicking **D (g3, 0)** flipped D and its right neighbor E (column 1).  
  - Clicking **F (g3, 0)** flipped F and its left neighbor E (column 3).  
  - Clicking **B (g3, 1)** flipped only B (column 2).  

**Application Procedure**  
1. **Identify the clicked cell's glyph and its original value (0 or 1)**.  
2. **Apply the rule for the glyph**:  
   - For **g1**:  
     - If 0: Flip the cell and right neighbor (or self if at column 3).  
     - If 1: Flip the cell only.  
   - For **g2**:  
     - If 0: Flip the cell only.  
     - If 1: Flip the cell and left neighbor (or self if at column 1).  
   - For **g3**:  
     - If 0: Flip the cell and right neighbor (or left neighbor if at column 3).  
     - If 1: Flip the cell only.  
3. **Update all affected cells simultaneously using the original board state**.  
4. **Clip at board boundaries** (no changes beyond the grid).  

**Unresolved Cases**  
- **g1's behavior when clicked on 1**: Confirmed by the final step (clicking I, 1 → 0), but no other observations.  
- **g3's edge cases**: Only tested for column 1 and 3; behavior for middle columns (e.g., column 2) is consistent with the rule.  

**Trajectory Cited**: H09 (steps 1–8).
