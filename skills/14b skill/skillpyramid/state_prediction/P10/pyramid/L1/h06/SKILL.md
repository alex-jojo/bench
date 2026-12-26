---
name: state-prediction-p10-h06
description: |
  Skill for Instance P10 with reused toggle operation
---

# Skill for Instance P10

## Glyph g1
**Rule**: Clicking a `g1` button toggles the clicked cell's value (0 ↔ 1) using the shared atomic operation.  
**Evidence**:  
- Clicking `B` (g1, value 0) flipped it to 1.  
- Clicking `D` (g1, value 1) flipped it to 0.  
- Clicking `B` (g1, value 1) flipped it to 0.  

**Application**:  
[reuse skill: toggle-clicked-cell-value | when: g1 clicked | provides: single-cell toggle]  
No neighbors are affected by this operation.

---

## Glyph g2
**Rule**: Clicking a `g2` button toggles the clicked cell's value (0 ↔ 1) using the shared atomic operation.  
**Evidence**:  
- Clicking `F` (g2, value 1) flipped it to 0.  
- Clicking `E` (g2, value 0) flipped it to 1.  

**Application**:  
[reuse skill: toggle-clicked-cell-value | when: g2 clicked | provides: single-cell toggle]  
No neighbors are affected by this operation.

---

## Glyph g3
**Rule**: Clicking a `g3` button **when it is 1** flips the clicked cell and its **left neighbor** (if it exists). When it is 0, the rule is **not observed** (no evidence in the trajectory).  
**Evidence**:  
- Clicking `C` (g3, value 1) flipped `C` (1→0) and its left neighbor `B` (1→0).  
- Clicking `A` (g3, value 1) flipped `A` (1→0) but had no left neighbor, so only `A` changed.  

**Application**:  
[reuse skill: toggle-clicked-cell-value | when: g3 clicked | provides: single-cell toggle]  
If a `g3` cell is 1, clicking it toggles itself and its left neighbor (if it exists).  
If a `g3` cell is 0, the effect is **unknown** (no evidence in the trajectory).  

**Uncertainty**: The rule for `g3` when clicked on 0 is not determined by the given observations.
