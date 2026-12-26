---
name: state-prediction-p07-h04
description: |
  Skill for Instance P07
---

# Skill for Instance P07

## Glyph g1
**Evidence:**  
- Clicking **C** (g1, value 1) in step 2 flips it to 0.  
- Clicking **C** (g1, value 0) in step 6 flips it to 1.  
- Clicking **G** (g1, value 1) in step 5 flips it to 0.  

**Rule:**  
When a **g1** cell is clicked, its value is flipped (0 ↔ 1). No neighbors are affected.  

---

## Glyph g2
**Evidence:**  
- Clicking **H** (g2, value 1) in step 4 flips it to 0.  
- Clicking **A** (g2, value 1) would flip it to 0 (not observed in this trajectory).  

**Rule:**  
When a **g2** cell is clicked, its value is flipped (0 ↔ 1). No neighbors are affected.  

---

## Glyph g3
**Evidence:**  
- Clicking **B** (g3, value 1) in step 1 flips it to 0.  
- Clicking **D** (g3, value 0) in step 3 flips it to 1.  

**Rule:**  
When a **g3** cell is clicked, its value is flipped (0 ↔ 1). No neighbors are affected.  

---

## Application Procedure
To predict the board after a click:  
1. Identify the clicked cell's glyph and its current value (0 or 1).  
2. Flip the clicked cell's value (0 → 1, 1 → 0).  
3. Leave all other cells unchanged.  

**Note:** The evidence from trajectory H04 shows that **no neighbor cells are affected** for any glyph. The rules apply only to the clicked cell, regardless of its original value (0 or 1).  

**Unresolved Cases:**  
- No observations of neighbor interactions for any glyph.  
- Rules are inferred solely from the given trajectory and may not generalize to all possible scenarios.  

**Cited Trajectory:** H04 (steps 1–6).
