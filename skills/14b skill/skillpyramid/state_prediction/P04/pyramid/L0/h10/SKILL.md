---
name: state-prediction-p04-h10
description: |
  Provisional Skill for Instance P04
---

# Provisional Skill for Instance P04

## Glyph g1
**Observed Behavior:**  
- Clicking a g1 cell (e.g., I) when it is **0** flips the cell to **1**.  
- **No evidence** for behavior when a g1 cell is **1**.  

**Application Procedure:**  
- Clicking a g1 cell toggles its value. If the cell is **0**, it becomes **1**. The effect is **local** (only the clicked cell).  
- **Uncertainty:** The rule for g1 when the cell is **1** is untested. This may require further observations.

**Supporting Evidence:**  
- Trajectory H10, step 2: Clicking I (g1, value 0) → I changes from 0 → 1.

---

## Glyph g2
**Observed Behavior:**  
- Clicking a g2 cell (e.g., H) **always** flips the **clicked cell** and its **right neighbor** (if within bounds).  
- This applies regardless of the original value (0 or 1).  

**Application Procedure:**  
- When a g2 cell is clicked, toggle the cell and its **right neighbor** (if exists).  
- **Example:** Clicking H (g2) in column 2 toggles H and I (column 3).  

**Supporting Evidence:**  
- Trajectory H10, step 1: Clicking H (g2, value 1) → H and I (both 1 → 0).  
- Trajectory H10, step 4: Clicking H (g2, value 0) → H (0 → 1) and I (1 → 0).  

---

## Glyph g3
**Observed Behavior:**  
- Clicking a g3 cell **always** flips the **clicked cell** and its **left neighbor** (if within bounds).  
- This applies regardless of the original value (0 or 1).  

**Application Procedure:**  
- When a g3 cell is clicked, toggle the cell and its **left neighbor** (if exists).  
- **Example:** Clicking C (g3) in column 3 toggles B (column 2) and C. Clicking A (g3) in column 1 toggles only A (no left neighbor).  

**Supporting Evidence:**  
- Trajectory H10, step 3: Clicking C (g3, value 1) → B and C toggled (B: 0 → 1, C: 1 → 0).  
- Trajectory H10, step 5: Clicking A (g3, value 1) → A toggled (1 → 0).  
- Trajectory H10, step 6: Clicking E (g3, value 0) → D and E toggled (D: 1 → 0, E: 0 → 1).  

---

## Summary of Applicability
- **g1:** Rule applies to toggling the cell, but **untested** when the cell is 1.  
- **g2 and g3:** Rules are **confirmed** for both 0 and 1 values, with directional effects (right for g2, left for g3).  
- **Boundaries:** Changes are clipped at the board edges (e.g., no left neighbor for column 1, no right neighbor for column 3).  

**Unresolved Cases:**  
- g1 behavior when clicked on a 1.  
- No evidence for chained clicks or interactions between glyphs.
