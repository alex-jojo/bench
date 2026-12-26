---
name: state-prediction-p12-h02
description: |
  Skill for Instance P12
---

# Skill for Instance P12

## Glyph g1 (Buttons B, F, I)
**Evidence:**  
- Clicking **B (1)** in step 3 (value 1) flipped **B** and **C** (right neighbor).  
- Clicking **F (0)** in step 4 (value 0) flipped **F** only.  

**Rule:**  
When clicking a **g1** cell:  
- If the cell is **1**, flip itself and the cell to the **right** (if within bounds).  
- If the cell is **0**, flip **only itself**.  

**Application:**  
For a click on a **g1** cell:  
1. Check its current value.  
2. [reuse skill: cell-toggle | when: clicking g1 cell | provides: toggle cell's value]  
3. If **1**, flip the cell to the right (if valid).  

---

## Glyph g2 (Buttons A, D, E)
**Evidence:**  
- Clicking **D (1)** in step 1 (value 1) flipped **D** and **A** (cell above).  
- Clicking **A (0)** in step 2 (value 0) caused **no changes**.  

**Rule:**  
When clicking a **g2** cell:  
- If the cell is **1**, flip itself and the cell **above** (if within bounds).  
- If the cell is **0**, **no changes** occur.  

**Application:**  
For a click on a **g2** cell:  
1. Check its current value.  
2. [reuse skill: cell-toggle | when: clicking g2 cell | provides: toggle cell's value]  
3. If **0**, do nothing.  
4. If **1**, flip the cell above (if valid).  

---

## Glyph g3 (Buttons C, G, H)
**Evidence:**  
No clicks on **g3** cells in the provided trajectory.  

**Rule:**  
**Undetermined** from this data. No observations of g3 interactions.  

**Application:**  
No rule can be inferred for **g3** based on the given trajectory. Further data is required.  

---

### Notes  
- **Unresolved Cases:** g3's behavior is unknown.  
- **Boundary Handling:** Rules for g1 and g2 clip at board edges (e.g., no right neighbor for column 3, no above neighbor for row 1).  
- **Terminal Reward:** The trajectory’s final state (101011100) did not match the goal (101010000), so no reward was earned.
