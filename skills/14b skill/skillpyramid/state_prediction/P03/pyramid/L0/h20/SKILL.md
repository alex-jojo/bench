---
name: state-prediction-p03-h20
description: |
  Skill for Instance P03
---

### Skill for Instance P03

#### Glyph g1  
**Rule**: When a cell with glyph `g1` is clicked:  
- If the cell's value is **1**, toggle itself and the cell to the **right** (if within bounds).  
- If the cell's value is **0**, toggle only itself.  

**Supporting Evidence**:  
- **Step 1**: Clicking `B` (g1, value 1) toggled itself (B: 1→0) and the cell to the right (E: 0→1).  
- **Step 2**: Clicking `H` (g1, value 1) toggled itself (H: 1→0) and the cell to the right (I: 0→1).  
- **Step 5**: Clicking `B` (g1, value 0) toggled only itself (B: 0→1).  

**Unresolved Cases**:  
- The rule for `g1` in columns 1 or 3 (not observed in this trajectory) is untested.  
- No evidence of interactions with other cells (e.g., diagonals or below) when `g1` is 1.  

---

#### Glyph g2  
**Rule**: When a cell with glyph `g2` is clicked:  
- Toggle itself.  

**Supporting Evidence**:  
- **Step 8**: Clicking `A` (g2, value 0) toggled itself (A: 0→1).  

**Unresolved Cases**:  
- No observations of `g2` cells with value 1.  
- Unclear if the rule applies to all positions (e.g., boundaries).  

---

#### Glyph g3  
**Rule**: When a cell with glyph `g3` is clicked:  
- Toggle itself, regardless of its value.  

**Supporting Evidence**:  
- **Step 3**: Clicking `G` (g3, value 1) toggled itself (G: 1→0).  
- **Step 4**: Clicking `D` (g3, value 0) toggled itself (D: 0→1).  
- **Step 6**: Clicking `G` (g3, value 0) toggled itself (G: 0→1).  

**Unresolved Cases**:  
- No evidence of interactions with neighboring cells when `g3` is clicked.  
- Limited data (only three observed clicks).  

---

### Application Procedure  
1. **For g1**: Check the clicked cell's value. If **1**, toggle itself and the right neighbor (if in column 2). If **0**, toggle only itself.  
2. **For g2**: Toggle the clicked cell regardless of its value.  
3. **For g3**: Toggle the clicked cell regardless of its value.  

**Note**: Rules are provisional and based on limited observations. Unobserved scenarios (e.g., `g1` in columns 1/3, `g2` with value 1) remain unconfirmed.
