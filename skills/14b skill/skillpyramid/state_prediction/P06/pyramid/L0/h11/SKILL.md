---
name: state-prediction-p06-h11
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### Glyph g1
**Rule**:  
- **When clicked cell is 0**: Flip the clicked cell, its **right neighbor**, and its **down neighbor**.  
- **When clicked cell is 1**: Flip only the clicked cell.  

**Evidence**:  
- **Step 4**: Clicking E (g1, value 0) flipped E (self), F (right), and H (down).  
- **Step 7**: Clicking G (g1, value 1) flipped only G (self).  

**Application**:  
For a clicked cell with glyph g1:  
1. Check its original value (0 or 1).  
2. If 0, flip itself, right neighbor (if exists), and down neighbor (if exists).  
3. If 1, flip only itself.  

---

#### Glyph g2
**Rule**:  
- **When clicked cell is 0**: Flip the clicked cell and its **left neighbor**.  
- **When clicked cell is 1**: Flip only the clicked cell.  

**Evidence**:  
- **Step 2**: Clicking C (g2, value 0) flipped C (self) and A (left).  
- **Step 3**: Clicking A (g2, value 1) flipped only A (self).  

**Application**:  
For a clicked cell with glyph g2:  
1. Check its original value (0 or 1).  
2. If 0, flip itself and left neighbor (if exists).  
3. If 1, flip only itself.  

---

#### Glyph g3
**Rule**:  
- **Always flip only the clicked cell**, regardless of its original value (0 or 1).  

**Evidence**:  
- **Step 1**: Clicking B (g3, value 0) flipped only B.  
- **Step 5**: Clicking F (g3, value 1) flipped only F.  
- **Step 6**: Clicking D (g3, value 0) flipped only D.  

**Application**:  
For a clicked cell with glyph g3:  
1. Flip only the clicked cell.  

---

### Notes on Uncertainty  
- **Unresolved Cases**:  
  - The rules for g1 and g2 apply only to the observed transitions in this instance. No evidence is provided for edge cases (e.g., clicking a corner cell with g1 and value 0, which would flip only self and one neighbor).  
  - No evidence of interactions between glyphs or chained effects (e.g., flipping a neighbor that triggers another rule).  

- **Boundary Handling**:  
  - Neighbors outside the board are ignored (e.g., flipping "left" of A or "down" of I has no effect).  

This skill applies to any 3x3 board with glyphs g1, g2, g3, using the inferred transition rules.
