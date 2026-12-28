---
name: state-prediction-p04-h14
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph `g1` flips it from `1` to `0`.  
  - **Evidence**:  
    - Step 4: Clicking `D` (g1, `1`) → `D` becomes `0`.  
    - Step 6: Clicking `I` (g1, `1`) → `I` becomes `0`.  
  - **Unconfirmed**: No observed changes when `g1` is clicked on a `0` cell.  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph `g2` flips it from `0` to `1` and flips its **left and right neighbors**.  
  - **Evidence**:  
    - Step 1: Clicking `F` (g2, `0`) → `F` becomes `1` (no neighbors flipped).  
    - Step 2: Clicking `B` (g2, `0`) → `B` becomes `1`, and `C` (right neighbor) flips from `0` to `1`.  
    - Step 8: Clicking `H` (g2, `0`) → `H` becomes `1`, and `G` (left neighbor) and `I` (right neighbor) flip from `0` to `1`.  
  - **Unconfirmed**: No evidence for `g2` on `1` cells (only observed flipping `1` → `0` in Step 3).  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph `g3` flips it from `1` to `0`.  
  - **Evidence**:  
    - Step 5: Clicking `E` (g3, `1`) → `E` becomes `0`.  
  - **Unconfirmed**: No observed changes when `g3` is clicked on a `0` cell.  

---

### **Application Procedure**
1. **For g1**:  
   - If the cell is `1`, clicking it flips it to `0`.  
   - If the cell is `0`, no change (unconfirmed).  

2. **For g2**:  
   - If the cell is `0`, flip it to `1` and toggle its **left and right neighbors** (flip `0` → `1` and `1` → `0`).  
   - If the cell is `1`, flip it to `0` (observed in Step 3).  

3. **For g3**:  
   - If the cell is `1`, flip it to `0`.  
   - If the cell is `0`, no change (unconfirmed).  

---

### **Unresolved Cases**
- **g1 and g3**: No evidence for behavior on `0` cells.  
- **g2**: Uncertain if the rule applies to `1` cells (only observed flipping `1` → `0`).  

This skill is based on the observed transitions in the trajectory and assumes rules apply independently of the goal or remaining clicks.
