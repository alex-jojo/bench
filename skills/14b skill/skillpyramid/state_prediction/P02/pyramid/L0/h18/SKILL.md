---
name: state-prediction-p02-h18
description: |
  Skill for Instance P02
---

# Skill for Instance P02

## Glyph g1 Rules
**Observed Behavior:**  
- When a **g1** cell is **1** (original value), clicking it **flips the cell and its down neighbor**.  
- **No evidence** exists for **g1** cells with **original value 0** (no such clicks in the trajectory).  

**Supporting Evidence:**  
- **Step 1:** Clicking **F (g1)** with original value **1** flipped **F (from 1→0)** and **I (down neighbor, 0→1)**.  

**Application Procedure:**  
- For a **g1** cell with value **1**, flip the cell and its **down neighbor** (if in bounds).  
- For **g1** cells with value **0**, the rule is **untested** and **unknown**.

---

## Glyph g2 Rules
**Observed Behavior:**  
- Clicking a **g2** cell **always flips only the cell**, regardless of its original value (**0** or **1**).  

**Supporting Evidence:**  
- **Step 6:** Clicking **E (g2)** with original value **0** flipped **E (0→1)**.  
- **Step 7:** Clicking **C (g2)** with original value **1** flipped **C (1→0)**.  

**Application Procedure:**  
- For any **g2** cell, clicking it **flips only the cell**.  
- **No neighbors** are affected.

---

## Glyph g3 Rules
**Observed Behavior:**  
- When a **g3** cell is **0** (original value), clicking it **flips only the cell**.  
- When a **g3** cell is **1** (original value), clicking it **flips the cell and its right neighbor** (if in bounds).  

**Supporting Evidence:**  
- **Step 2:** Clicking **B (g3)** with original value **0** flipped **B (0→1)**.  
- **Step 4:** Clicking **B (g3)** with original value **1** flipped **B (1→0)** and **C (right neighbor, 0→1)**.  
- **Step 5:** Clicking **G (g3)** with original value **1** flipped **G (1→0)** and **H (right neighbor, 1→0)**.  
- **Step 3:** Clicking **I (g3)** with original value **1** flipped **I (1→0)** (no right neighbor to affect).  

**Application Procedure:**  
- For a **g3** cell:  
  - If original value is **0**, flip **only the cell**.  
  - If original value is **1**, flip the **cell and its right neighbor** (if in bounds).  

---

## Notes on Uncertainty
- **g1** rules for **original value 0** are **untested**.  
- All other rules are **fully supported** by the trajectory.  
- Rules apply **independently of board boundaries** (e.g., right/down neighbors are ignored if out of bounds).
