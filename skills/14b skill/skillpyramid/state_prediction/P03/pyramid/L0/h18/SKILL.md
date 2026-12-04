---
name: state-prediction-p03-h18
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Rule**: When a cell with glyph `g1` is clicked **and its value is 1**, toggle the cell itself and the cell to its **right**.  
**Evidence**:  
- In trajectory **H18**, clicking **H** (g1, value 1) changed **H** and **I** from `1` to `0` (before: `111011111` → after: `111011100`).  
- Neighboring cells **E** and **G** remained unchanged, confirming the rule applies only to the clicked cell and its immediate right neighbor.  

**Unresolved Cases**:  
- No evidence for clicking a `g1` cell with value `0`.  

**Application**:  
1. Identify the clicked cell's value (before the click).  
2. If the value is `1`, toggle the cell and its right neighbor (clip at board boundaries).  
3. Apply changes **simultaneously** using the original board state.  

---

## Glyph g2
**Rule**: When a cell with glyph `g2` is clicked **and its value is 1**, toggle the cell itself and the cell to its **left**.  
**Evidence**:  
- In trajectory **H18**, clicking **C** (g2, value 1) changed **B** and **C** from `1` to `0` (before: `111011100` → after: `100011100`).  
- Neighboring cells **A** and **D** remained unchanged, confirming the rule applies only to the clicked cell and its immediate left neighbor.  

**Unresolved Cases**:  
- No evidence for clicking a `g2` cell with value `0`.  

**Application**:  
1. Identify the clicked cell's value (before the click).  
2. If the value is `1`, toggle the cell and its left neighbor (clip at board boundaries).  
3. Apply changes **simultaneously** using the original board state.  

---

## Glyph g3
**Rule**: When a cell with glyph `g3` is clicked, toggle the cell itself **regardless of its current value (0 or 1)**.  
**Evidence**:  
- In trajectory **H18**, clicking **D** (g3, value 1) changed **D** from `1` to `0` (before: `111111011` → after: `111011011`).  
- Clicking **G** (g3, value 0) changed **G** from `0` to `1` (before: `111011011` → after: `111011111`).  

**Unresolved Cases**:  
- No evidence for interactions with neighboring cells (rule applies only to the clicked cell).  

**Application**:  
1. Toggle the clicked cell's value (0 → 1 or 1 → 0).  
2. Ignore neighboring cells.  
3. Apply changes **simultaneously** using the original board state.  

---

## Summary of Uncertainty  
- **g1** and **g2** rules are only validated for clicks on `1` values. Behavior for `0` is untested.  
- **g3** has no evidence of neighbor interactions, but the rule is fully supported for self-toggle.  
- All rules apply **independently of the goal** and **remaining clicks**, as per the problem statement.
