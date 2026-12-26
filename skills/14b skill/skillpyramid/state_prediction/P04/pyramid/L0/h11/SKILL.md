---
name: state-prediction-p04-h11
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### **Glyph g1**  
- **Rule**: Clicking a `g1` cell when it is **0** flips **only the clicked cell**.  
- **Evidence**:  
  - In trajectory `H11`, clicking `I` (g1, value 0) flipped only `I` from 0 to 1.  
- **Application**:  
  - If a `g1` cell is 0, flip it to 1.  
  - If a `g1` cell is 1, no changes occur (no evidence for this case).  

---

#### **Glyph g2**  
- **Rule**: Clicking a `g2` cell when it is **0** flips **the clicked cell and its right neighbor** (if in bounds).  
- **Evidence**:  
  - In trajectory `H11`, clicking `H` (g2, value 0) flipped `H` (0→1) and its right neighbor `I` (1→0).  
- **Application**:  
  - If a `g2` cell is 0, flip it and its right neighbor.  
  - If a `g2` cell is 1, no changes occur (no evidence for this case).  

---

#### **Glyph g3**  
- **Rule**:  
  - If a `g3` cell is **0**, flip **the clicked cell and its left neighbor** (if in bounds).  
  - If a `g3` cell is **1**, flip **the clicked cell and its left neighbor** (if in bounds).  
- **Evidence**:  
  - Clicking `C` (g3, 0) flipped `C` and its left neighbor `B` (1→0).  
  - Clicking `A` (g3, 1) flipped only `A` (no left neighbor).  
  - Clicking `E` (g3, 1) flipped `E` and its left neighbor `D` (1→0).  
- **Application**:  
  - Always flip the clicked `g3` cell and its left neighbor (if in bounds), regardless of the clicked cell’s value.  

---

### Unresolved Cases  
- **g1** and **g2** rules for **1**-valued cells are **untested** (no evidence in the trajectory).  
- **g3** rules for **1**-valued cells are **observed to match 0-valued behavior**, but the problem statement allows for potential differences.  

### Prediction Procedure  
To predict the board after a click:  
1. Identify the clicked cell’s glyph and its value (0 or 1).  
2. Apply the glyph-specific rule:  
   - **g1**: Flip only the clicked cell if it was 0.  
   - **g2**: Flip the clicked cell and its right neighbor if it was 0.  
   - **g3**: Flip the clicked cell and its left neighbor (if in bounds), regardless of its value.  
3. Clip changes at board boundaries (e.g., no left neighbor for column 1).  
4. Apply all changes simultaneously using the original board state.  

**Cited Trajectory**: `H11` (steps 1–5).
