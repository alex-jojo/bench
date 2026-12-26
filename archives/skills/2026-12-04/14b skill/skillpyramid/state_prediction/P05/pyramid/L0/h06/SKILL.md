---
name: state-prediction-p05-h06
description: |
  Provisional Skill for Instance P05
---

# Provisional Skill for Instance P05

## Glyph g1 (buttons B, H)
**Evidence**:  
- **Step 2**: Clicking B (g1=1) flipped B (1→0) and E (0→1).  
- **Step 4**: Clicking H (g1=0) flipped H (0→1) with no other changes.  

**Rule**:  
When a g1 cell is clicked:  
- If the cell is **1**, flip itself and the cell **below** (if in bounds).  
- If the cell is **0**, flip only itself.  

**Application**:  
Identify the clicked cell's value. If 1, flip it and the cell directly below. If 0, flip only the clicked cell. Clip at board boundaries.  

---

## Glyph g3 (buttons D, E, F, I)  
**Evidence**:  
- **Step 1**: Clicking D (g3=0) flipped D (0→1) and E (1→0).  
- **Step 3**: Clicking I (g3=1) flipped I (1→0) with no other changes.  

**Rule**:  
When a g3 cell is clicked:  
- If the cell is **0**, flip itself and the cell **to the right** (if in bounds).  
- If the cell is **1**, flip only itself.  

**Application**:  
Identify the clicked cell's value. If 0, flip it and the cell to the right. If 1, flip only the clicked cell. Clip at board boundaries.  

---

## Glyph g2 (buttons A, C, G)  
**Observation**:  
No clicks on g2 cells in the provided trajectory.  

**Rule**:  
**Unobserved**. No evidence from this trajectory to determine g2's behavior.  

**Application**:  
Cannot infer rules for g2 from this data. Further observations are required.  

---

## Summary  
- **g1 and g3** have conditional rules based on the clicked cell's value (0 or 1).  
- **g2** remains undetermined in this context.  
- All changes occur simultaneously using the original board state.
