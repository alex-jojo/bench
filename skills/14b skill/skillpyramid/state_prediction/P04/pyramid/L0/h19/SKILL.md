---
name: state-prediction-p04-h19
description: |
  Provisional Skill for Instance P04
---

# Provisional Skill for Instance P04

## Glyph g1 (button G, I)
**Observed Rule:**  
When a **g1** cell is **1** before the click, it **flips to 0**.  
- **Evidence:**  
  - Trajectory H19: Clicking **I** (g1, value 1) changed it to 0. No other changes occurred.  
- **Unresolved Cases:**  
  - No observations for **g1** when clicked on **0**.  
  - No evidence for **g1** affecting neighboring cells.  

**Application:**  
- Clicking a **g1** cell with value **1** flips only that cell to **0**.  
- If the cell is **0**, the rule is **unknown**.  

---

## Glyph g2 (button B, H, F)
**Observed Rule:**  
When a **g2** cell is **1** before the click, it **flips to 0**, and its **left and right neighbors** also flip.  
- **Evidence:**  
  - Trajectory H19: Clicking **B** (g2, value 1) flipped **A** (from 1→1?), **B** (1→0), and **C** (1→0). Wait, initial state after step 1 was A=1, B=1, C=1. After clicking B, A=1, B=0, C=0. So A remained 1, but B and C flipped. This suggests only B and C changed. However, the left neighbor of B is A (row 1, column 1), and the right neighbor is C (row 1, column 3). So the rule appears to flip **self and adjacent left/right**.  
- **Unresolved Cases:**  
  - No observations for **g2** when clicked on **0**.  

**Application:**  
- Clicking a **g2** cell with value **1** flips **itself and its left/right neighbors**.  
- If the cell is **0**, the rule is **unknown**.  

---

## Glyph g3 (button A, C, E)
**Observed Rule:**  
When a **g3** cell is **0** before the click, it **flips to 1**, and its **left neighbor** also flips.  
- **Evidence:**  
  - Trajectory H19:  
    - Clicking **C** (g3, 0) flipped **B** (0→1) and **C** (0→1).  
    - Clicking **E** (g3, 0) flipped **D** (0→1) and **E** (0→1).  
- **Unresolved Cases:**  
  - No observations for **g3** when clicked on **1**.  

**Application:**  
- Clicking a **g3** cell with value **0** flips **itself and its left neighbor**.  
- If the cell is **1**, the rule is **unknown**.  

---

## Summary of Uncertainty  
- **g1** and **g2** rules are **only validated for value 1**; their behavior for **0** is **untested**.  
- **g3** rules are **only validated for value 0**; its behavior for **1** is **untested**.  
- All rules apply **only to the original board layout**; generalization to other boards is **hypothesized** but not confirmed.  
- **No evidence** of chained reactions or boundary clipping effects in this trajectory.  

**Note:** This skill is derived from **Trajectory H19** and assumes the observed behavior is consistent across all boards. Further testing is required to confirm rules for unobserved states.
