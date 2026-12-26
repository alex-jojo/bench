---
name: state-prediction-p06-h08
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
**Evidence**:  
- **Step 1**: Clicking E (g1, value 1) flipped E (1→0), F (right, 0→1), and H (down, 1→0).  
- **Step 2**: Clicking G (g1, value 0) flipped G (0→1) and H (right, 0→1).  
- **Step 5**: Clicking E (g1, value 0) flipped E (0→1), F (right, 1→0), and H (down, 1→0).  

**Rule**:  
When a **g1** cell is clicked:  
- **Flip the clicked cell** (regardless of its value).  
- **Flip the right and down neighbors** (if within bounds).  
- **Neighbor updates**: The right and down neighbors are flipped (0→1 or 1→0) based on their original value.  

**Application**:  
For any **g1** cell clicked:  
1. Flip the cell itself.  
2. For each of its **right** and **down** neighbors (if they exist), flip their value.  

---

#### **Glyph g2**  
**Evidence**:  
- **Step 3**: Clicking C (g2, value 1) flipped C (1→0), B (left, 0→1), and H (3,2, 0→1).  
- **Step 4**: Clicking A (g2, value 0) flipped A (0→1) only.  

**Rule**:  
When a **g2** cell is clicked:  
- **If the clicked cell is 0**: Flip the cell only.  
- **If the clicked cell is 1**: Flip the cell, its **left neighbor**, and **some other neighbor** (e.g., down-left or diagonal). However, the specific stencil is **unclear** due to inconsistent neighbor updates (e.g., H in Step 3).  

**Application**:  
For **g2** cells:  
- Clicking a **0** flips only the cell.  
- Clicking a **1** flips the cell and its **left neighbor**.  
- **Uncertainty**: The additional change to H in Step 3 may involve a diagonal or down-left neighbor, but this is not fully confirmed.  

---

#### **Glyph g3**  
**Observation**:  
- **No recorded clicks** on **g3** in the provided trajectory (H08).  
- **No evidence** to infer rules for g3.  

**Application**:  
- **No rule** can be determined for **g3** based on the given data. Further observations are required.  

---

### Summary  
- **g1** rules are fully supported by the trajectory.  
- **g2** rules are partially supported, with uncertainty about the full stencil for clicked value 1.  
- **g3** rules are **undetermined** in this context.  

**Trajectory ID**: H08  
**Unresolved Cases**: g2's full stencil for clicked value 1, g3 rules.
