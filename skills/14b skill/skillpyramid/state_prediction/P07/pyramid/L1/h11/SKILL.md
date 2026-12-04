---
name: state-prediction-p07-h11
description: |
  Provisional Skill for Instance P07
---

# Provisional Skill for Instance P07

## Glyph g1
**Rule**: [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle clicked cell's value]
**Evidence**:  
- **Step 3** (clicking C, g1, value 1): C toggled from 1→0.  
- **Step 4** (clicking I, g1, value 0): I toggled from 0→1.  
- **Step 1** (clicking G, g1, value 0): G toggled from 0→1.  
**Unresolved Cases**: No evidence of neighbor interaction for g1.  

## Glyph g2
**Rule**: [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle clicked cell's value]
**Evidence**:  
- **Step 5** (clicking A, g2, value 1): A toggled from 1→0.  
- **Step 7** (clicking H, g2, value 0): H toggled from 0→1.  
**Unresolved Cases**: No evidence of neighbor interaction for g2.  

## Glyph g3
**Rule**:  
- If the clicked **g3** cell is **0**, toggle **itself** and the **immediate left neighbor** (if it exists).  
- If the clicked **g3** cell is **1**, toggle **only itself**.  
**Evidence**:  
- **Step 2** (clicking D, g3, value 1): D toggled from 1→0. No neighbor change.  
- **Step 6** (clicking E, g3, value 0): E toggled from 0→1 and D (left neighbor) toggled from 0→1.  
- **Step 8** (clicking B, g3, value 0): B toggled from 0→1 and A (left neighbor) toggled from 0→1.  
**Unresolved Cases**:  
- If a **g3** cell is **0** and on the **left edge** (e.g., position A), does it toggle only itself? (Not tested in this trajectory.)  

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value** before the click (0 or 1).  
3. **Apply the rule**:  
   - For **g1** or **g2**: [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle clicked cell's value]  
   - For **g3**:  
     - If the cell is **0**, toggle itself and the **left neighbor** (if in bounds).  
     - If the cell is **1**, toggle only itself.  
4. **Update all affected cells simultaneously** using the original board state.  

**Note**: This skill applies to boards with the same glyph distribution as P07. Unresolved cases (e.g., g3 on the left edge) require further testing.
