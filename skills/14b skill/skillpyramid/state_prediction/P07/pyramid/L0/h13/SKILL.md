---
name: state-prediction-p07-h13
description: |
  Skill for Instance P07
---

# Skill for Instance P07

## Glyph g1
**Observed Rule:**  
Clicking a **g1** cell with value **0** flips it to **1**. No neighboring cells are affected.  

**Evidence:**  
- **Trajectory H13, Step 1:** Clicking **G** (g1, value 0) changed it to 1. No other cells changed.  
- **Trajectory H13, Step 3:** Clicking **C** (g1, value 0) changed it to 1. No other cells changed.  

**Unresolved Cases:**  
- What happens when a **g1** cell with value **1** is clicked? Not observed in the trajectory.  

---

## Glyph g2
**Observed Rule:**  
Clicking a **g2** cell with value **0** flips it to **1**. No neighboring cells are affected.  

**Evidence:**  
- **Trajectory H13, Step 4:** Clicking **H** (g2, value 0) changed it to 1. No other cells changed.  

**Unresolved Cases:**  
- What happens when a **g2** cell with value **1** is clicked? Not observed in the trajectory.  

---

## Glyph g3
**Observed Rule:**  
Clicking a **g3** cell with value **1** flips it to **0**. No neighboring cells are affected.  

**Evidence:**  
- **Trajectory H13, Step 2:** Clicking **B** (g3, value 1) changed it to 0. No other cells changed.  

**Unresolved Cases:**  
- What happens when a **g3** cell with value **0** is clicked? Not observed in the trajectory.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1) before the click.  
3. **Apply the rule for that glyph and value:**  
   - **g1 (value 0):** Flip the cell to 1.  
   - **g2 (value 0):** Flip the cell to 1.  
   - **g3 (value 1):** Flip the cell to 0.  
4. **Ignore neighbors** unless additional evidence (not present here) indicates otherwise.  

**Note:** Rules for unobserved cases (e.g., g1 on 1, g2 on 1, g3 on 0) are **not established** by this trajectory.
