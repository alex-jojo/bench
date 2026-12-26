---
name: state-prediction-p11-h03
description: |
  Skill for Instance P11 with shared toggle capability
---

# Skill for Instance P11

## Glyph g1
**Rule:** Clicking a g1 cell triggers [reuse skill: cell-toggle-self | when: clicked | provides: toggle cell]. No neighbors are affected.  
**Evidence:**  
- **Trajectory H03 Step 1:** Clicking G (g1, value 1) flipped G from 1 to 0.  
- **Trajectory H03 Step 2:** Clicking B (g1, value 0) flipped B from 0 to 1.  
- **Trajectory H03 Step 7:** Clicking B (g1, value 0) flipped B from 0 to 1.  
**Application:** When a g1 cell is clicked, its value is toggled (0→1 or 1→0) using the shared `cell-toggle-self` skill. Neighboring cells remain unchanged.

---

## Glyph g2
**Rule:** Clicking a g2 cell triggers [reuse skill: cell-toggle-self | when: clicked | provides: toggle cell]. If the original value was 0, check the left neighbor (if it exists) and the diagonally down-left neighbor (if it exists). Flip their values based on the original clicked cell and neighbor values.  
**Evidence:**  
- **Trajectory H03 Step 5:** Clicking C (g2, value 0) flipped E (diagonally down-left) from 1 to 0.  
- **Trajectory H03 Step 8:** Clicking C (g2, value 0) flipped B (left neighbor) from 0 to 1.  
**Unresolved Cases:**  
- **Trajectory H03 Step 4:** Clicking D (g2, value 0) had no effect (no left or down-left neighbor).  
- **Trajectory H03 Step 6:** Clicking E (g2, value 0) had no effect (possibly due to neighbor state or position).  
**Application:** When a g2 cell is clicked, its value is toggled (via `cell-toggle-self`). If the original value was 0, check for valid left and diagonally down-left neighbors and flip their values based on the original clicked cell and neighbor values.

---

## Glyph g3
**Rule:** Clicking a g3 cell triggers [reuse skill: cell-toggle-self | when: clicked | provides: toggle cell]. No neighbors are affected.  
**Evidence:**  
- **Trajectory H03 Step 3:** Clicking H (g3, value 1) flipped H from 1 to 0.  
**Unresolved Cases:**  
- Only one observed click for g3. No evidence of neighbor effects.  
**Application:** When a g3 cell is clicked, its value is toggled (0→1 or 1→0) using the shared `cell-toggle-self` skill. Neighboring cells remain unchanged.

---

## Summary
- **g1, g2, and g3** now all use the shared `cell-toggle-self` skill to toggle the clicked cell's value.  
- **g2** retains its neighbor interaction rules for original value 0, but the self-toggle is now standardized.  
- **Unresolved:** The behavior of g2 when the clicked cell is 1 or in edge positions needs additional data to confirm.
