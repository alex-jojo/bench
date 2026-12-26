---
name: state-prediction-p01-h19
description: |
  Skill for Instance P01
---

# Skill for Instance P01

## Glyph g1
**Rule:** Clicking a g1 cell flips its value (0→1 or 1→0).  
**Supporting Evidence:**  
- **Trajectory H19, Step 2:** Clicking A (g1, value 1) flipped it to 0.  
- **Trajectory H19, Step 5:** Clicking H (g1, value 1) flipped it to 0.  
- **Trajectory H19, Step 6:** Clicking A (g1, value 0) flipped it to 1.  
- **Trajectory H19, Step 7:** Clicking I (g1, value 0) flipped it to 1.  
**Application:** When a g1 cell is clicked, its value is toggled regardless of its original state. No neighbor changes are affected.

---

## Glyph g2
**Rule:**  
- If a g2 cell is **0** when clicked, it flips to 1.  
- If a g2 cell is **1** when clicked, it flips to 0 and its **right neighbor** also flips to 0.  
**Supporting Evidence:**  
- **Trajectory H19, Step 3:** Clicking E (g2, value 1) flipped E to 0 and F (right neighbor) to 0.  
- **Trajectory H19, Step 8:** Clicking G (g2, value 0) flipped G to 1 (no neighbor changes).  
**Application:**  
- For a g2 cell:  
  - Check its original value.  
  - If 0: Flip the cell.  
  - If 1: Flip the cell and its right neighbor (if within bounds).  

---

## Glyph g3
**Rule:**  
- If a g3 cell is **0** when clicked, it flips to 1.  
- If a g3 cell is **1** when clicked, the effect is **unobserved** in the provided data.  
**Supporting Evidence:**  
- **Trajectory H19, Step 1:** Clicking B (g3, value 0) flipped it to 1.  
- **Trajectory H19, Step 4:** Clicking D (g3, value 0) flipped it to 1.  
**Application:**  
- For a g3 cell:  
  - If 0: Flip the cell.  
  - If 1: **Unknown** (no data available to determine behavior).  

---

**Unresolved Cases:**  
- The effect of clicking a g3 cell with value 1 remains undetermined due to lack of observed data.  
- All other rules are supported by the provided trajectory.
