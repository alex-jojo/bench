---
name: state-prediction-p06-h12
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g2**
- **Rule for clicked cell value 0**:  
  - The clicked cell **flips from 0 to 1**.  
  - **Neighbors are unchanged** (no modifications to adjacent cells).  
  - **Applies to all cells with glyph g2**.  
  - **Evidence**: Clicking C (g2, 0) flipped C to 1; neighbors B (1) and D (0) remained unchanged. Clicking H (g2, 0) flipped H to 1; neighbors G (0), I (1), and E (1) remained unchanged.  

- **Rule for clicked cell value 1**:  
  - **Unconfirmed** due to no observed clicks on g2 cells with value 1 in the trajectory.  
  - **Assumed**: If a g2 cell is 1, it flips to 0 (as per flip logic), but no evidence from the provided steps.  

---

#### **Glyph g1**
- **Rule for clicked cell value 0**:  
  - The clicked cell **flips from 0 to 1**.  
  - **Neighbors with value 1 are set to 0**.  
  - **Applies to all cells with glyph g1**.  
  - **Evidence**: Clicking E (g1, 0) flipped E to 1; neighbors F (1) and H (1) changed to 0. Clicking I (g1, 1) flipped I to 0; neighbors H (0) and G (1) remained unchanged.  

- **Rule for clicked cell value 1**:  
  - The clicked cell **flips from 1 to 0**.  
  - **Neighbors are unchanged**.  
  - **Evidence**: Clicking I (g1, 1) flipped I to 0; neighbors H (0) and G (1) remained unchanged.  

---

#### **Glyph g3**
- **Rule for clicked cell value 0**:  
  - The clicked cell **flips from 0 to 1**.  
  - **Neighbors are unchanged**.  
  - **Applies to all cells with glyph g3**.  
  - **Evidence**: Clicking F (g3, 0) flipped F to 1; neighbors E (1), G (1), and C (1) remained unchanged.  

- **Rule for clicked cell value 1**:  
  - **Unconfirmed** due to no observed clicks on g3 cells with value 1 in the trajectory.  
  - **Assumed**: If a g3 cell is 1, it flips to 0 (as per flip logic), but no evidence from the provided steps.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the rule**:  
   - For **g2** or **g3** with value 0: Flip the cell to 1; neighbors remain unchanged.  
   - For **g1** with value 0: Flip the cell to 1; neighbors with value 1 are set to 0.  
   - For **g1** with value 1: Flip the cell to 0; neighbors remain unchanged.  
   - For **g2** or **g3** with value 1: Assume flip to 0 (no evidence from trajectory).  
4. **Simultaneously update all affected cells** using the original board state.  

### **Unresolved Cases**
- **g2 and g3 with value 1**: No observed clicks on these glyphs with value 1. Rules for these cases are **unconfirmed** and **not inferred** from the provided trajectory.  
- **g1 with value 1**: While the rule for flipping to 0 is inferred, the effect on neighbors is not tested in the trajectory.  

### **Supporting Evidence**
- **Trajectory H12**:  
  - Clicking g2 (C, 0) → C flips to 1; neighbors unchanged.  
  - Clicking g2 (H, 0) → H flips to 1; neighbors unchanged.  
  - Clicking g1 (E, 0) → E flips to 1; neighbors F and H change from 1 to 0.  
  - Clicking g1 (I, 1) → I flips to 0; neighbors unchanged.  
  - Clicking g3 (F, 0) → F flips to 1; neighbors unchanged.  

This skill is grounded in the observed transitions and applies to all boards and goals, with unresolved cases marked for further testing.
