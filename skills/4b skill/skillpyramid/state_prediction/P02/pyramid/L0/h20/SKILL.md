---
name: state-prediction-p02-h20
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule for clicked cell = 1**:  
  - Flip the clicked cell (0 → 1 or 1 → 0).  
  - Flip the **down neighbor** (row +1, same column).  
- **Rule for clicked cell = 0**:  
  - Flip the clicked cell (0 → 1 or 1 → 0).  
  - Flip the **up neighbor** (row -1, same column).  
- **Applicability**:  
  - Applies to cells with glyph g1.  
  - Neighbors are clipped at boundaries (e.g., top/bottom edges).  
- **Unresolved Cases**:  
  - No observed cases where g1 is clicked with a 0 and affects a right/left neighbor.  

#### **Glyph g2**
- **Rule for clicked cell = 1**:  
  - Flip the clicked cell (0 → 1 or 1 → 0).  
- **Rule for clicked cell = 0**:  
  - Flip the **up neighbor** (row -1, same column).  
- **Applicability**:  
  - Applies to cells with glyph g2.  
- **Unresolved Cases**:  
  - No observed cases where g2 is clicked with a 0 and affects a down neighbor.  

#### **Glyph g3**
- **Rule for clicked cell = 1**:  
  - Flip the clicked cell (0 → 1 or 1 → 0).  
  - Flip the **right neighbor** (same row, column +1).  
- **Rule for clicked cell = 0**:  
  - Flip the clicked cell (0 → 1 or 1 → 0).  
- **Applicability**:  
  - Applies to cells with glyph g3.  
- **Unresolved Cases**:  
  - No observed cases where g3 is clicked with a 0 and affects a down neighbor.  

---

### **Supporting Evidence from Trajectory**
1. **g1 (A, C, F, I)**:  
   - Clicking A (g1=1) flipped A to 0 and D (down) to 1.  
   - Clicking F (g1=0) flipped F to 1 (no neighbor changes).  
   - Clicking C (g1=1) flipped C to 0 (no neighbor changes).  

2. **g2 (B, D, E, H)**:  
   - Clicking C (g2=1) flipped C to 0 (no neighbor changes).  
   - Clicking D (g2=0) flipped A (up) to 0 (no other changes).  

3. **g3 (G, B, H)**:  
   - Clicking G (g3=1) flipped G to 0 and H (right) to 0.  
   - Clicking G (g3=0) flipped G to 1 (H remained 0).  

---

### **Application Procedure**
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the clicked cell's state** (0 or 1).  
3. **Apply the corresponding rule**:  
   - For **g1**:  
     - If clicked=1 → flip itself and down neighbor.  
     - If clicked=0 → flip itself and up neighbor.  
   - For **g2**:  
     - If clicked=1 → flip itself.  
     - If clicked=0 → flip up neighbor.  
   - For **g3**:  
     - If clicked=1 → flip itself and right neighbor.  
     - If clicked=0 → flip itself.  
4. **Clip at boundaries** (e.g., no up/down neighbors for top/bottom rows).  
5. **Apply changes simultaneously** using the original board state before the click.  

---

### **Unresolved Cases**
- **g1**: No evidence for interactions with left/right neighbors.  
- **g2**: No evidence for interactions with down neighbors.  
- **g3**: No consistent pattern for 0-clicked cells beyond flipping itself.  

This skill is grounded in the observed trajectory but acknowledges uncertainties in untested scenarios.
