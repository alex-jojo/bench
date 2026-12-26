---
name: state-prediction-p08-h03
description: |
  Skill for Instance P08
---

# Skill for Instance P08

## Glyph g1
**Rule:** Clicking a `g1` button flips the clicked cell (0→1 or 1→0).  
**Evidence:**  
- Trajectory H03, step 4: Clicked `I` (g1, value 0) → flipped to 1.  
- Trajectory H03, step 7: Clicked `I` (g1, value 1) → flipped to 0.  
**Application:** When a `g1` button is clicked, its value is inverted regardless of its original state.  

---

## Glyph g2
**Rule:** Clicking a `g2` button flips the clicked cell (0→1 or 1→0).  
**Evidence:**  
- Trajectory H03, step 2: Clicked `G` (g2, value 1) → flipped to 0.  
- Trajectory H03, step 5: Clicked `C` (g2, value 0) → flipped to 1.  
- Trajectory H03, step 6: Clicked `D` (g2, value 0) → flipped to 1.  
**Application:** When a `g2` button is clicked, its value is inverted regardless of its original state.  

---

## Glyph g3
**Rule:** Clicking a `g3` button flips the clicked cell **only if it is 1** (1→0). The effect when clicked on 0 is **not observed** in this trajectory.  
**Evidence:**  
- Trajectory H03, step 1: Clicked `F` (g3, value 1) → flipped to 0.  
- Trajectory H03, step 3: Clicked `A` (g3, value 1) → flipped to 0.  
**Uncertainty:** No observations exist for `g3` buttons clicked on 0. The rule for 0 is **unresolved**.  

---

## Summary of Applicability
- **g1** and **g2** rules are fully supported by observed transitions.  
- **g3** rule applies only to 1s in the observed data; behavior for 0s is unknown.  
- All changes occur **simultaneously** using the original board state. Neighboring cells are **not affected** in the observed steps for all glyphs.  

**Note:** This skill is based on the provided trajectory (H03). Unobserved cases (e.g., `g3` on 0) require further testing.
