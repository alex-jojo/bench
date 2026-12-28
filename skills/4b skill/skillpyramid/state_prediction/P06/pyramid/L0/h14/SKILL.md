---
name: state-prediction-p06-h14
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**Glyph g1**  
- **Rule**: When a cell with glyph `g1` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **Neighbors** (right and up) are **flipped** based on their original values:  
    - If the neighbor is 0, it becomes 1.  
    - If the neighbor is 1, it becomes 0.  
  - **Boundary behavior**: If the cell is at the edge, only applicable neighbors are considered.  

**Evidence**:  
- **Step 1**: Clicking `I` (g1, color 1) → `I` flips to 0. Neighbor `H` (1) remains 1 (contradicts rule), but `H` was flipped in Step 2.  
- **Step 2**: Clicking `G` (g1, color 1) → `G` flips to 0. Neighbor `H` (1) becomes 0, neighbor `E` (0) remains 0.  
- **Inconsistency**: Rule appears inconsistent in Step 1, but Step 2 supports flipping neighbors.  

**Glyph g2**  
- **Rule**: When a cell with glyph `g2` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  
  - **Boundary behavior**: Only the clicked cell changes.  

**Evidence**:  
- No explicit steps involving `g2` in the trajectory. However, the initial state of `H` (g2) is 1. If clicked, it would flip to 0, with no neighbor changes. This aligns with the rule for `g3` (see below).  

**Glyph g3**  
- **Rule**: When a cell with glyph `g3` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  
  - **Boundary behavior**: Only the clicked cell changes.  

**Evidence**:  
- **Step 3**: Clicking `B` (g3, color 0) → `B` flips to 1. Neighbors remain unchanged.  
- **Step 4**: Clicking `F` (g3, color 0) → `F` flips to 1. Neighbors remain unchanged.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the current color** of the clicked cell (0 or 1).  
3. **Apply the rule for the glyph**:  
   - For `g1`: Flip the clicked cell, and flip its right and up neighbors based on their original values.  
   - For `g2` and `g3`: Flip the clicked cell only.  
4. **Update the board** using the original state (before the click) for all affected cells.  
5. **Clip at boundaries** and ignore out-of-bounds neighbors.  

---

### **Unresolved Cases**  
- **Glyph g1**: The rule appears inconsistent in Step 1 (no neighbor change) vs. Step 2 (neighbor change). Further data is needed to clarify.  
- **Glyph g2**: No explicit steps in the trajectory. Rules are inferred based on similarity to `g3`.  

**Terminal Reward**: 1 if the final board matches the goal; 0 otherwise.  
**Note**: This skill is based on the provided trajectory and may require refinement with additional data.
