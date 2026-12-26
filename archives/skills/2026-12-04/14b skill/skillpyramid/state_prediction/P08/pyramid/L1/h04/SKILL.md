---
name: state-prediction-p08-h04
description: |
  Provisional Skill for Instance P08
---

# Provisional Skill for Instance P08

## Glyph g1
**Rule:** Clicking a g1 cell toggles its state (0 ↔ 1).  
**Supporting Evidence:**  
- **Trajectory H04 Step 3:** Clicking I (g1, value 0) changed it to 1.  
**Unresolved Cases:**  
- No observations exist for clicking a g1 cell with value 1. The rule for toggling 1→0 remains untested.  

**Application Procedure:**  
- When clicking a g1 cell:  
  - [reuse skill: toggle-cell-value | when: clicking a g1 cell | provides: toggle cell value]  
  - (Hypothetical: If the cell were 1, this would set it to 0.)  

---

## Glyph g2  
**Rule:** Clicking a g2 cell toggles its state (0 ↔ 1).  
**Supporting Evidence:**  
- **Trajectory H04 Step 1:** Clicking C (g2, value 1) changed it to 0.  
- **Trajectory H04 Step 5:** Clicking G (g2, value 0) changed it to 1.  
- **Trajectory H04 Step 6:** Clicking D (g2, value 1) changed it to 0.  

**Unresolved Cases:**  
- None. The rule is consistently supported by multiple examples.  

**Application Procedure:**  
- When clicking a g2 cell:  
  - [reuse skill: toggle-cell-value | when: clicking a g2 cell | provides: toggle cell value]  
  - No other cells are affected.  

---

## Glyph g3  
**Rule:** Clicking a g3 cell with value 1 flips itself and the cell to the right (if it exists). Clicking a g3 cell with value 0 has no effect.  
**Supporting Evidence:**  
- **Trajectory H04 Step 2:** Clicking H (g3, value 1) flipped H (1→0) and I (1→0).  
- **Trajectory H04 Step 4:** Clicking A (g3, value 1) flipped A (1→0) and B (1→0).  

**Unresolved Cases:**  
- No observations exist for clicking a g3 cell with value 0. The rule for 0→no change is inferred but untested.  
- No examples of clicking a g3 cell on the rightmost column (e.g., F) to confirm boundary behavior.  

**Application Procedure:**  
- When clicking a g3 cell:  
  - If the cell is 1:  
    - [reuse skill: toggle-cell-value | when: cell is 1 | provides: toggle cell value]  
    - If the cell has a right neighbor (within bounds), toggle that neighbor’s value.  
  - If the cell is 0:  
    - No changes occur.  

---

## Summary of Observations  
- **g1:** Only one example (0→1). Rule for 1→0 is unconfirmed.  
- **g2:** Consistently toggles the cell (0↔1).  
- **g3:** Flips itself and right neighbor when value is 1. Rule for 0→no change is inferred but untested.  

**Boundary Behavior:**  
- For g3, flipping stops at board edges (e.g., rightmost column has no right neighbor).  
- All changes are applied simultaneously using the original board state.  

**Uncertainties:**  
- g1’s behavior for value 1.  
- g3’s behavior for value 0.  
- g3’s boundary behavior for rightmost column (untested).
