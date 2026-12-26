---
name: state-prediction-p08-h16
description: |
  Skill for Instance P08
---

# Skill for Instance P08

## Glyph g1 Rules
**Observations:**  
- Clicking **g1** when the cell is **0** flips only the clicked cell.  
  *Example:* Clicking **I** (g1, value 0) in state `001011100` → `001011101`.  
- Clicking **g1** when the cell is **1** flips the clicked cell and its **down neighbor**.  
  *Example:* Clicking **E** (g1, value 1) in state `001011101` → `001001111` (E and H flipped).  

**Application:**  
When clicking a **g1** cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, flip it and the cell directly **below** (if within bounds).  

---

## Glyph g2 Rules  
**Observations:**  
- Clicking **g2** when the cell is **0** flips only the clicked cell.  
  *Example:* Clicking **C** (g2, value 0) in state `100011110` → `001011110` (later steps show only C changed).  

**Unresolved Cases:**  
- No observed clicks on **g2** with value **1**. The effect of clicking a **g1** or **g2** cell with value **1** is **not confirmed** by the trajectory.  

**Application:**  
When clicking a **g2** cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, **unknown** effect (no evidence).  

---

## Glyph g3 Rules  
**Observations:**  
- Clicking **g3** when the cell is **1** flips only the clicked cell.  
  *Examples:*  
  - Clicking **H** (g3, value 1) in state `100011110` → `100011100`.  
  - Clicking **A** (g3, value 1) in state `100011100` → `000011100`.  

**Unresolved Cases:**  
- No observed clicks on **g3** with value **0**. The effect of clicking a **g3** cell with value **0** is **not confirmed** by the trajectory.  

**Application:**  
When clicking a **g3** cell:  
- If the cell is **1**, flip it.  
- If the cell is **0**, **unknown** effect (no evidence).  

---

## Summary  
- **g1** has **confirmed** rules for both 0 and 1.  
- **g2** and **g3** have **confirmed** rules only for value 0.  
- **g2** and **g3** rules for value 1 are **untested** in this trajectory.  
- Always apply rules **simultaneously** using the **original board state**.  
- **Clip at board boundaries** (e.g., no out-of-bounds neighbors).  

**Trajectory Evidence:** H16 (steps 1–5).
