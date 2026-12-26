---
name: state-prediction-p06-h14
description: |
  Provisional Skill for Instance P06
---

# Provisional Skill for Instance P06

## Glyph g1
**Evidence**: 
- Clicking **I** (g1, value 1) changed it to 0. No other cells changed.
- Clicking **G** (g1, value 1) changed it to 0. No other cells changed.

**Rule**:  
When a **g1** cell is clicked, it toggles its value (1 → 0 or 0 → 1). No neighboring cells are affected.  
**Uncertainty**:  
The rule is inferred from two instances where g1 cells were 1 before clicking. The effect of clicking a g1 cell with value 0 is untested.

---

## Glyph g3
**Evidence**: 
- Clicking **B** (g3, value 0) changed it to 1. No other cells changed.
- Clicking **F** (g3, value 0) changed it to 1. No other cells changed.

**Rule**:  
When a **g3** cell is clicked, it toggles its value (0 → 1 or 1 → 0). No neighboring cells are affected.  
**Uncertainty**:  
The rule is inferred from two instances where g3 cells were 0 before clicking. The effect of clicking a g3 cell with value 1 is untested.

---

## Glyph g2
**Evidence**:  
No clicks on g2 cells in the trajectory (buttons A, C, D, H are g2).

**Rule**:  
**Unestablished**. No observations of g2 cells being clicked.  
**Uncertainty**:  
No data to infer transition rules for g2.

---

## Application Procedure
1. **For g1**: Clicking a g1 cell toggles its value (0 ↔ 1). Apply this change to the clicked cell only.  
2. **For g3**: Clicking a g3 cell toggles its value (0 ↔ 1). Apply this change to the clicked cell only.  
3. **For g2**: No rule is known. Avoid clicking g2 cells unless further evidence is available.  

**Trajectory ID**: H14  
**Observed Transitions**:  
- g1 (1 → 0) on I and G.  
- g3 (0 → 1) on B and F.  
**Unresolved Cases**:  
- g1 (0 → ?), g3 (1 → ?), and g2 (unknown).
