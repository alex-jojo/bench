---
name: state-prediction-p05-h01
description: |
  Provisional Skill for Instance P05
---

# Provisional Skill for Instance P05

## Glyph g1: Toggle Self and Cell Below  
**Supporting Evidence**:  
- **Step 5**: Clicking **F** (g1, value 0) toggled **F** (from 0→1) and **I** (from 0→1).  
- **Step 7**: Clicking **H** (g1, value 1) toggled **H** (from 1→0) with no change to cells below (out of bounds).  

**Application Procedure**:  
When clicking a **g1** cell:  
1. Toggle the clicked cell (regardless of its value).  
2. If the cell is not in the bottom row, toggle the cell directly below.  

**Unresolved Cases**:  
- No observed examples of g1 toggling differently for 0 vs. 1. The rule assumes uniform behavior, but this is not definitively proven by the data.

---

## Glyph g2: Toggle Self Only  
**Supporting Evidence**:  
- **Step 2**: Clicking **G** (g2, value 0) toggled **G** (0→1).  
- **Step 3**: Clicking **C** (g2, value 1) toggled **C** (1→0).  
- **Step 4**: Clicking **G** (g2, value 1) toggled **G** (1→0).  

**Application Procedure**:  
When clicking a **g2** cell:  
1. Toggle the clicked cell (regardless of its value).  
2. No other cells are affected.  

**Unresolved Cases**:  
- No observed examples of g2 affecting neighbors. The rule assumes self-only toggling, but this is not definitively proven by the data.

---

## Glyph g3: Toggle Self and Cell to the Right  
**Supporting Evidence**:  
- **Step 1**: Clicking **E** (g3, value 1) toggled **E** (1→0) and **F** (0→1).  
- **Step 6**: Clicking **D** (g3, value 0) toggled **D** (0→1) and **E** (0→1).  

**Application Procedure**:  
When clicking a **g3** cell:  
1. Toggle the clicked cell (regardless of its value).  
2. If the cell is not in the rightmost column, toggle the cell directly to the right.  

**Unresolved Cases**:  
- No observed examples of g3 toggling differently for 0 vs. 1. The rule assumes uniform behavior, but this is not definitively proven by the data.

---

## Summary  
The rules are derived from observed transitions in trajectory **H01**. While the data supports the described behavior for each glyph, the possibility of value-dependent neighbor effects (as mentioned in the task) remains untested. The rules apply to this instance and may generalize to other boards.
