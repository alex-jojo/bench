---
name: state-prediction-p07-h08
description: |
  Skill for Instance P07 with self-toggle reuse
---

# Skill for Instance P07

## Glyph g1
**Observations:**
- Clicked **G** (g1, value 1) → flipped **G** from 1 to 0.  
**Evidence:** Only one observed interaction.  
**Rule:** When a **g1** cell is clicked and its value is **1**, [reuse skill: cell-self-toggle | when: cell value is 1 | provides: toggle cell's value].  
**Application:** Clicking a g1 cell with value 1 triggers self-toggle via [reuse skill: cell-self-toggle].  
**Unresolved:** No evidence for g1 behavior when clicked on a 0.  

---

## Glyph g3
**Observations:**
- Clicked **E** (g3, value 0) → flipped **E** (0 → 1) and **D** (0 → 1).  
- Clicked **D** (g3, value 1) → flipped **D** (1 → 0).  
**Evidence:** Two interactions confirm distinct behaviors for 0 and 1.  
**Rule:**  
- When a **g3** cell is clicked and its value is **0**, it flips itself and its **left neighbor** (if within bounds).  
- When a **g3** cell is clicked and its value is **1**, [reuse skill: cell-self-toggle | when: cell value is 1 | provides: toggle cell's value].  
**Application:**  
- For a g3 cell with value 0: toggle the cell and its left neighbor.  
- For a g3 cell with value 1: toggle only the cell itself via [reuse skill: cell-self-toggle].  
**Unresolved:** No evidence for g3 behavior when clicked on a 0 in other positions (e.g., edge cells).  

---

## Glyph g2
**Observations:**
- Clicked **F** (g2, value 0) → flipped **F** (0 → 1).  
- Clicked **H** (g2, value 1) → flipped **H** (1 → 0) and **I** (1 → 0).  
- Clicked **A** (g2, value 1) → flipped **A** (1 → 0) (no change to **B**).  
- Clicked **F** (g2, value 1) → flipped **F** (1 → 0).  
**Evidence:** Contradictory behavior for g2 when clicked on 1.  
**Rule:**  
- When a **g2** cell is clicked and its value is **0**, [reuse skill: cell-self-toggle | when: cell value is 0 | provides: toggle cell's value].  
- When a **g2** cell is clicked and its value is **1**, [reuse skill: cell-self-toggle | when: cell value is 1 | provides: toggle cell's value], then toggle the **right neighbor** (if within bounds and the neighbor is 1).  
**Application:**  
- For a g2 cell with value 0: toggle itself via [reuse skill: cell-self-toggle].  
- For a g2 cell with value 1: toggle itself via [reuse skill: cell-self-toggle], then toggle the right neighbor (if valid and the neighbor is 1).  
**Unresolved:** Inconsistent behavior in **Trajectory H08** (e.g., A and F clicks on 1). This may reflect edge-case behavior or incomplete data.  

---

## Summary
- **g1** and **g3** now delegate self-toggle behavior to [reuse skill: cell-self-toggle] where applicable.  
- **g2** retains glyph-specific neighbor rules but uses [reuse skill: cell-self-toggle] for 0- and 1-value clicks.  
- **Untested possibilities:** g1 behavior on 0, g3 behavior on 0 at board edges, and g2 behavior on 1 in different contexts.  
- **Rule application:** Use the above rules to predict board states, noting uncertainties where evidence is sparse.
