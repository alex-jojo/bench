---
name: state-prediction-p01-h14
description: |
  Skill for Instance P01
---

# Skill for Instance P01

## Glyph g1
**Rule:** Clicking a g1 cell toggles its value (0 ↔ 1) and affects **no neighbors**.  
**Evidence:**  
- Clicking **I** (g1, value 0) in step 1 flipped I to 1 (no neighbor changes).  
- Clicking **H** (g1, value 1) in step 2 flipped H to 0 (no neighbor changes).  
- Clicking **I** (g1, value 1) in step 7 flipped I to 0 (no neighbor changes).  
- Clicking **H** (g1, value 1) in step 8 flipped H to 0 (no neighbor changes).  

**Application:** When a g1 cell is clicked, flip its value only.  

---

## Glyph g2
**Rule:** Clicking a g2 cell **with value 1** toggles its value and the **right neighbor** (cell to the immediate right). If the neighbor is at the board boundary, it is **not affected**.  
**Evidence:**  
- Clicking **G** (g2, value 1) in step 3 flipped G (1→0) and right neighbor **H** (0→1).  
- Clicking **E** (g2, value 1) in step 4 flipped E (1→0) and right neighbor **F** (1→0).  

**Unresolved Case:** No observations of g2 clicked on 0.  
**Application:** If a g2 cell is 1, flip it and its right neighbor. If the right neighbor is out-of-bounds, only flip the g2 cell.  

---

## Glyph g3
**Rule:** Clicking a g3 cell toggles its value (0 ↔ 1) and affects **no neighbors**.  
**Evidence:**  
- Clicking **D** (g3, value 1) in step 5 flipped D (1→0) (no neighbor changes).  
- Clicking **C** (g3, value 0) in step 6 flipped C (0→1) (no neighbor changes).  

**Application:** When a g3 cell is clicked, flip its value only.  

---

## Summary
- **g1** and **g3** always toggle only the clicked cell.  
- **g2** toggles the clicked cell and its right neighbor **only when the clicked cell is 1**.  
- **Unresolved:** The effect of clicking g2 on 0 is not observed in this trajectory.
