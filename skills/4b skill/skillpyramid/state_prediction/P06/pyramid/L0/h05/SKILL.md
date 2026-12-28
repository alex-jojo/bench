---
name: state-prediction-p06-h05
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph **g1** is clicked, it **flips the cell** and **flips the cell to the left** (if it exists).  
- **Evidence**:  
  - Clicking **I (g1)** in the fourth step: I flipped from 0 → 1, and H (left) remained 1. This suggests the rule applies only to the clicked cell and its left neighbor.  
  - Clicking **I (g1)** again in the fourth step: I flipped from 0 → 1, and H (left) remained 1.  
- **Application**:  
  - Clicking a g1 cell flips the cell and its left neighbor. If the left neighbor is out of bounds (e.g., I), only the cell itself is flipped.

#### **Glyph g2**
- **Rule**: When a cell with glyph **g2** is clicked, it **flips the cell** and **flips the cell to the left** (if it exists).  
- **Evidence**:  
  - Clicking **A (g2)** in the first step: A flipped from 1 → 0, and B (right) remained 0. However, the third step (clicking **C (g2)**) caused B (left of C) to flip from 0 → 1. This suggests the rule applies to the left neighbor.  
  - Clicking **A (g2)** again in the fifth step: A flipped from 1 → 0, and D (below) flipped from 1 → 0. This inconsistency suggests the rule may also involve the cell below, but this is unverified.  
- **Application**:  
  - Clicking a g2 cell flips the cell and its left neighbor. If the left neighbor is out of bounds, only the cell itself is flipped.  

#### **Glyph g3**
- **Rule**: When a cell with glyph **g3** is clicked, it **flips the cell** and **flips the cell to the right** (if it exists).  
- **Evidence**:  
  - Clicking **B (g3)** in the initial state: Not directly observed, but inferred from the trajectory.  
  - Clicking **D (g3)** in the initial state: Not directly observed, but inferred from the trajectory.  
- **Application**:  
  - Clicking a g3 cell flips the cell and its right neighbor. If the right neighbor is out of bounds, only the cell itself is flipped.

---

### **Unresolved Cases**
- **g2**: The rule for g2 is inconsistent in the first and fifth steps (D flips in fifth step but not in first). This suggests the rule may also involve the cell below, but this is not confirmed by the provided trajectory.  
- **g3**: No direct observations of g3 clicks in the trajectory, so the rule remains unverified.  

### **Application Procedure**
1. **For g1**: Click a g1 cell. Flip the cell and its left neighbor (if exists).  
2. **For g2**: Click a g2 cell. Flip the cell and its left neighbor (if exists).  
3. **For g3**: Click a g3 cell. Flip the cell and its right neighbor (if exists).  

**Note**: Rules for g2 and g3 are inferred based on the trajectory and may require further validation.
