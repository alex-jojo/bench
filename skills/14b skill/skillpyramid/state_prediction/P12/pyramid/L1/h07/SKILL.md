---
name: state-prediction-p12-h07
description: |
  Provisional Skill for Instance P12 with atomic toggle reuse
---

# Provisional Skill for Instance P12

## Glyph g1
**Rule**: Clicking a g1 cell flips the cell itself and the cell directly below it (if within board boundaries).  
**Evidence**:  
- **Trajectory H07, Step 1**: Clicking B (g1, value 0) flipped B and E (directly below).  
- **Trajectory H07, Step 2**: Clicking F (g1, value 0) flipped F and I (directly below).  
- **Trajectory H07, Step 5**: Clicking F (g1, value 1) flipped F and I (directly below).  

**Application**:  
[reuse skill: cell-toggle | when: cell click | provides: base value inversion]  
Then, toggle the cell directly below (if exists).  

---

## Glyph g2  
**Rule**: Clicking a g2 cell flips the cell itself and the cell directly below it (if within board boundaries).  
**Evidence**:  
- **Trajectory H07, Step 3**: Clicking A (g2, value 1) flipped A and D (directly below).  
- **Trajectory H07, Step 7**: Clicking A (g2, value 0) flipped A and D (directly below).  

**Application**:  
[reuse skill: cell-toggle | when: cell click | provides: base value inversion]  
Then, toggle the cell directly below (if exists).  

---

## Glyph g3  
**Rule**: Clicking a g3 cell flips only the cell itself.  
**Evidence**:  
- **Trajectory H07, Step 4**: Clicking C (g3, value 0) flipped only C.  
- **Trajectory H07, Step 6**: Clicking G (g3, value 1) flipped only G.  

**Application**:  
[reuse skill: cell-toggle | when: cell click | provides: base value inversion]  

---

## Unresolved Cases  
- **g1/g2 on bottom row**: No observed clicks on g1/g2 in the bottom row (e.g., I), so behavior at board boundaries is inferred but not confirmed.  
- **g3 on edge cells**: Confirmed for left (G) and top (C) edges, but not tested for right or bottom edges.  

**Note**: The rules for g1 and g2 are identical based on current evidence. Further observations would be needed to confirm if they are distinct.
