---
name: state-prediction-p04-h04
description: |
  Skill for Instance P04
---

# Skill for Instance P04

## Glyph g1
**Observations:**  
- Clicking g1 toggles the cell's state (0 ↔ 1) **regardless** of its initial value.  
- No neighboring cells are affected.  

**Evidence:**  
- Step 3: Clicking **I** (g1, initial value 1) → I toggles to 0.  
- Step 4: Clicking **G** (g1, initial value 0) → G toggles to 1.  
- Step 5: Clicking **D** (g1, initial value 1) → D toggles to 0.  

**Application:**  
When clicking a g1 cell, flip its value (0→1 or 1→0). Do not alter other cells.

---

## Glyph g2
**Observations:**  
- If the clicked g2 cell is **1**, it toggles itself and the **cell to its right**.  
- If the clicked g2 cell is **0**, it toggles only itself.  

**Evidence:**  
- Step 1: Clicking **B** (g2, initial value 1) → B toggles to 0, and **C** (right neighbor) toggles to 1.  
- Step 2: Clicking **F** (g2, initial value 0) → F toggles to 1 (no other changes).  

**Application:**  
When clicking a g2 cell:  
- If the cell is **1**, toggle itself and the cell to the right (clip at board boundaries).  
- If the cell is **0**, toggle only itself.  

---

## Glyph g3
**Observations:**  
- **No evidence** from this trajectory. No g3 cells were clicked.  

**Unresolved Cases:**  
- The rules for g3 are **untested** in this data. Possible behaviors include toggling itself, affecting neighbors, or conditional rules based on initial value.  

**Application:**  
- No rule can be inferred from this trajectory. Further observations are required.  

---

### Notes
- All changes are applied **simultaneously** using the **original board state** before the click.  
- Rules for g1 and g2 are consistent with the observed transitions.  
- This skill applies to **any board** with the same glyphs, assuming the rules are universal.
