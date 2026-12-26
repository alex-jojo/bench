---
name: state-prediction-p07-h19
description: |
  Provisional Skill for Instance P07 with cell-self-toggle reuse
---

# Provisional Skill for Instance P07

## Glyph g1
**Rule**: Clicking a cell with glyph `g1` toggles its value (0→1 or 1→0). No neighboring cells are affected.  
**Evidence**:  
- In trajectory H19, clicking `I` (g1, value 1) changed it to 0.  
- Later, clicking `I` (g1, value 0) changed it to 1.  
**Application**:  
[reuse skill: cell-self-toggle | when: cell is g1 | provides: toggle cell value only]  

---

## Glyph g2
**Rule**:  
- If the clicked cell is **0**, toggle it and the cell to the **left** (if within bounds).  
- If the clicked cell is **1**, toggle only the clicked cell.  
**Evidence**:  
- Clicking `F` (g2, value 1) in H19 changed F from 1→0 (no other changes).  
- Clicking `H` (g2, value 1) changed H from 1→0 (no other changes).  
- Clicking `F` (g2, value 0) later changed F from 0→1 and toggled `E` (left neighbor) from 0→1.  
**Application**:  
1. Check the clicked cell's value.  
2. If 0: Toggle the cell and its left neighbor (if exists).  
3. If 1: [reuse skill: cell-self-toggle | when: cell is g2 and value is 1 | provides: toggle cell value only]  

---

## Glyph g3
**Rule**:  
- If the clicked cell is **0**, toggle it and the cell to the **left** (if within bounds).  
- If the clicked cell is **1**, the effect is **untested** (no observations in this trajectory).  
**Evidence**:  
- Clicking `B` (g3, value 0) toggled B and its left neighbor `A`.  
- Clicking `D` (g3, value 0) toggled only D (no left neighbor).  
**Application**:  
1. If the cell is 0: Toggle it and its left neighbor (if exists).  
2. If the cell is 1: **Unknown** (no observed behavior).  

---

## Notes  
- The rules for `g2` and `g3` are **similar** for 0-values but differ in untested cases for `g3`.  
- Boundary clipping applies (e.g., no left neighbor for column 1).  
- Changes are applied **simultaneously** using the original board state.
