---
name: state-prediction-p04-h02
description: |
  Skill for Instance P04 with reused flip operation
---

# Skill for Instance P04

## Glyph g1 (Buttons D, G, I)
### Rule
Clicking a g1 cell flips the clicked cell.  
### Supporting Evidence
- **Step 2 (Click D)**: Original value of D was 1 → flipped to 0.  
- **Step 4 (Click G)**: Original value of G was 1 → flipped to 0.  
### Application Procedure
[reuse skill: flip-cell-value | when: clicking a g1 cell | provides: flip the clicked cell's value]  
When clicking a g1 cell, the clicked cell's value is toggled (0→1 or 1→0). No other cells are affected.

---

## Glyph g2 (Buttons B, H, F)
### Rule
Clicking a g2 cell flips the clicked cell and its right neighbor.  
### Supporting Evidence
- **Step 1 (Click H)**: H (0) flipped to 1; right neighbor I (1) flipped to 0.  
- **Step 3 (Click B)**: B (0) flipped to 1; right neighbor C (0) flipped to 1.  
### Application Procedure
[reuse skill: flip-cell-value | when: clicking a g2 cell | provides: flip the clicked cell's value]  
When clicking a g2 cell, flip the clicked cell using the shared operation, then flip the cell to its right. If the right neighbor is out of bounds, it remains unchanged.

---

## Glyph g3 (Buttons A, C, E)
### Rule
**Unresolved**  
No recorded attempts involve g3 cells, so their transition rules cannot be determined from the provided data.  
### Supporting Evidence
- No clicks on g3 cells in the trajectory.  
### Application Procedure
Rules for g3 are unknown. Further experimentation is required to infer their behavior.  

---

## Unresolved Cases
- **g3 Rules**: The absence of data involving g3 cells means their transition rules remain undetermined.  
- **Boundary Effects**: The rules for g1 and g2 assume that out-of-bounds neighbors are ignored (e.g., clicking a corner cell affects only adjacent cells). This aligns with the problem's boundary clipping rule.  

This skill applies to the recorded trajectory and generalizes to other boards with the same glyph rules.
