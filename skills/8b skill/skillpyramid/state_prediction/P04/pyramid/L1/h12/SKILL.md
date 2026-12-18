---
name: state-prediction-p04-h12
description: |
  Skill for P04: Button Transition Rules with flipped cell operation
---

# Skill for P04: Button Transition Rules

## Glyph Rule Inference

### g1 (Buttons: D, G, I)
**Rule:** Clicking a g1 cell [reuse skill: flip-cell-value | when: clicked | provides: cell flip]  
**Evidence:**  
- Clicking G (initial 0) → 1 (toggled)  
- Clicking I (initial 1) → 0 (toggled)  
- Clicking I (initial 0) → 1 (toggled)  
**Boundary Behavior:** No neighbor changes observed.  

### g2 (Buttons: B, F, H)
**Rule:** Clicking a g2 cell [reuse skill: flip-cell-value | when: clicked | provides: cell flip]  
**Evidence:**  
- Clicking H (initial 0) → 1 (toggled)  
**Boundary Behavior:** No neighbor changes observed.  

### g3 (Buttons: A, C, E)
**Rule:** Clicking a g3 cell [reuse skill: flip-cell-value | when: clicked | provides: cell flip] and toggles all cells in the same row and column (if within bounds).  
**Evidence:**  
- Clicking C (initial 1) → C toggles to 0, and adjacent cells B (row 1), D (column 1), F (row 1), G (column 1), I (row 3) toggle.  
  - Observed changes: B (0→1), G (0→1), I (0→1)  
  - D and F remained unchanged, suggesting partial rule application or boundary clipping.  

---

## Application Procedure

1. **For g1 (D, G, I):**  
   - [reuse skill: flip-cell-value | when: clicked | provides: cell flip]  
   - No neighbor changes.  

2. **For g2 (B, F, H):**  
   - [reuse skill: flip-cell-value | when: clicked | provides: cell flip]  
   - No neighbor changes.  

3. **For g3 (A, C, E):**  
   - [reuse skill: flip-cell-value | when: clicked | provides: cell flip]  
   - Toggle all cells in the same row and column (if within bounds).  

---

## Unresolved Cases

- **g3 Neighbor Scope:** The rule for g3 may involve additional neighbors or conditions not fully observed in the trajectory.  
- **Boundary Effects:** The observed changes for g3 suggest partial application of row/column toggles, but exact stencil is uncertain.  

This skill applies to the provided instance and may require adjustments for other boards.
