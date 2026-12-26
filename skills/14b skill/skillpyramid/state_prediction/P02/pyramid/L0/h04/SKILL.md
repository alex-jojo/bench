---
name: state-prediction-p02-h04
description: |
  State-Transition Rules for Glyphs in Instance P02
---

# State-Transition Rules for Glyphs in Instance P02

## Glyph g1
**Evidence:**  
- Clicking **A** (g1, value 0) in trajectory H04 flipped **A** only (from 0 to 1), with no changes to neighbors.  

**Rule:**  
When a **g1** cell is clicked and its original value is **0**, flip the **clicked cell only**. The effect of clicking a **g1** cell with value **1** is **not observed** in this trajectory.  

**Application:**  
For any **g1** cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, **no rule is established** from the given data.  

---

## Glyph g2
**Evidence:**  
- Clicking **E** (g2, value 0) in trajectory H04 flipped **E** and its **right neighbor F** (from 0→1 and 1→0).  
- Clicking **C** (g2, value 0) flipped **C** only (no right neighbor exists for column 3).  

**Rule:**  
When a **g2** cell is clicked and its original value is **0**, flip the **clicked cell** and its **right neighbor** (if within bounds). The effect of clicking a **g2** cell with value **1** is **not observed** in this trajectory.  

**Application:**  
For any **g2** cell:  
- If the cell is **0**, flip it and its **right neighbor** (if within bounds).  
- If the cell is **1**, **no rule is established** from the given data.  

---

## Glyph g3
**Evidence:**  
- Clicking **G** (g3, value 1) in trajectory H04 flipped **G** and its **right neighbor H** (from 1→0 and 1→0).  

**Rule:**  
When a **g3** cell is clicked and its original value is **1**, flip the **clicked cell** and its **right neighbor** (if within bounds). The effect of clicking a **g3** cell with value **0** is **not observed** in this trajectory.  

**Application:**  
For any **g3** cell:  
- If the cell is **1**, flip it and its **right neighbor** (if within bounds).  
- If the cell is **0**, **no rule is established** from the given data.  

---

## Notes on Uncertainty  
- **All glyphs** have **unobserved cases** (clicking on 1 for g1/g2, and 0 for g3).  
- The rules **do not trigger chained clicks** or depend on the goal or remaining clicks.  
- **Boundary clipping** applies: neighbors outside the board are ignored.  
- This skill is **specific to this instance** and may require refinement with additional observations.
