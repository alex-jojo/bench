---
name: state-prediction-p07-h14
description: |
  Skill for Instance P07 with reused basic flip operation
---

### Skill for Instance P07

#### **Glyph Rules**
1. **g1**:  
   - **Rule**: [reuse skill: state-prediction-p07-basic-flip | when: glyph is g1 | provides: cell flip]  
   - **Evidence**: Clicking button I (g1, 0) changed it to 1. Clicking button C (g1, 0) in other steps (not shown) would toggle it.  
   - **Application**: The basic-flip skill handles this operation.  

2. **g2**:  
   - **Rule**: [reuse skill: state-prediction-p07-basic-flip | when: glyph is g2 | provides: cell flip]  
   - **Evidence**: Clicking button F (g2, 0) changed it to 1. No neighbor changes observed.  
   - **Application**: The basic-flip skill handles this operation.  

3. **g3**:  
   - **Rule**: Clicking toggles the cell and its **left neighbor**.  
   - **Evidence**:  
     - Clicking E (g3, 0) toggled E and D.  
     - Clicking E again (g3, 1) toggled E and D back.  
     - Clicking B (g3, 1) toggled B and A.  
   - **Application**: For g3, the left neighbor is toggled if it exists. If the cell is on the leftmost column (e.g., A, D, G), only the cell is toggled.  

---

#### **Boundary Handling**
- **g3 on left edge**: If a g3 cell has no left neighbor (e.g., A, D, G), only the cell is toggled.  
- **Other glyphs**: No neighbor interactions are observed for g1 or g2.  

---

#### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check its original value** (0 or 1).  
3. **Apply the rule**:  
   - **g1/g2**: [reuse skill: state-prediction-p07-basic-flip | when: glyph is g1 or g2 | provides: cell flip]  
   - **g3**: Toggle the cell and its left neighbor (if exists).  
4. **Simultaneously update all cells** using the original board state.  

This skill is derived from the observed trajectory (H14) and applies to any board configuration in this instance.
