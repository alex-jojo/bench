---
name: state-prediction-p06-h12
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g2
**Transition Rule:** When a cell with glyph `g2` is clicked and its value is **0**, toggle the **clicked cell** and its **left neighbor**.  
**Evidence:**  
- **Trajectory H12, Step 1:** Clicking `C` (g2, value 0) toggled `C` and `B` (left neighbor).  
- **Trajectory H12, Step 2:** Clicking `H` (g2, value 0) toggled `H` and `G` (left neighbor).  

**Application:**  
- For a cell with `g2` and value 0, apply the rule to the clicked cell and its left neighbor (if within bounds).  

---

## Glyph g3
**Transition Rule:** When a cell with glyph `g3` is clicked and its value is **0**, toggle the **clicked cell only**.  
**Evidence:**  
- **Trajectory H12, Step 4:** Clicking `F` (g3, value 0) toggled `F` only.  

**Application:**  
- For a cell with `g3` and value 0, apply the rule to the clicked cell.  

---

## Glyph g1
**Transition Rule (Uncertain):** When a cell with glyph `g1` is clicked and its value is **1**, the behavior is **inconsistent** based on the observed trajectory.  
**Evidence:**  
- **Trajectory H12, Step 3:** Clicking `E` (g1, value 1) toggled `F` (right neighbor) and `H` (down neighbor).  
- **Trajectory H12, Step 5:** Clicking `I` (g1, value 1) toggled `I` only.  

**Unresolved Cases:**  
- The rule for `g1` when clicked on 1 is **not fully determined**. The observed changes (e.g., toggling `F` and `H` in one case, only `I` in another) suggest position-dependent behavior, which contradicts the requirement for glyph-based rules. Further data is needed to resolve this ambiguity.  

**Application (Hypothetical):**  
- If the rule is to toggle the clicked cell and its **down and right neighbors** (if they exist), this would explain both observed cases. However, this remains **unconfirmed** due to insufficient evidence.  

---

## Summary
- **g2 and g3 rules** are supported by the trajectory.  
- **g1 rule** is **inconclusive**; further observations are required to establish a consistent transition rule.  
- **No chained clicks or boundary clipping** was observed in the trajectory.  
- **Terminal reward** was 0, indicating the final board did not match the goal.
