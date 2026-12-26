---
name: state-prediction-p04-h15
description: |
  Skill for Instance P04: Glyph Transition Rules
---

# Skill for Instance P04: Glyph Transition Rules

## Glyph g1
**Rule:** Clicking a `g1` cell toggles its own state (0 ↔ 1).  
**Evidence:**  
- Clicking **G** (g1, 1 → 0) in step 1 and **D** (g1, 1 → 0) in step 4 toggled the cell itself.  
- Clicking **G** (g1, 0 → 1) in step 6 toggled the cell from 0 to 1.  
**Application:** When a `g1` cell is clicked, its value flips regardless of its original state. No neighboring cells are affected.

---

## Glyph g2
**Rule:** Clicking a `g2` cell toggles its own state **only if it was 1** before the click. The effect of clicking a `g2` cell with value 0 is untested.  
**Evidence:**  
- Clicking **F** (g2, 1 → 0) in step 3 and **H** (g2, 1 → 0) in step 7 toggled the cell itself.  
**Application:** If a `g2` cell is 1, clicking it toggles it to 0. If it is 0, the behavior is unknown and requires further testing.

---

## Glyph g3
**Rule:** Clicking a `g3` cell toggles its **left neighbor** (if it exists) **only if the clicked cell was 1** before the click. The effect of clicking a `g3` cell with value 0 is untested.  
**Evidence:**  
- Clicking **C** (g3, 1 → 0) in step 5 toggled its left neighbor **B** (0 → 1).  
**Application:** If a `g3` cell is 1, clicking it toggles the left neighbor (if within bounds). If the cell is 0, the behavior is unknown. No other cells are affected.

---

### Notes on Uncertainty
- **g2** and **g3** rules for 0-values are untested in this trajectory.  
- **g3**'s rule applies only to the left neighbor; boundary clipping ensures no out-of-bounds changes.  
- Rules are derived from observed transitions and apply to other boards unless contradicted by new data.
