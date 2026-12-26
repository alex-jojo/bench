---
name: state-prediction-p08-h06
description: |
  Skill for Instance P08: Glyph Transition Rules with Toggle Delegation
---

# Skill for Instance P08: Glyph Transition Rules with Toggle Delegation

## Glyph g1
**Evidence:**  
- Clicking **I (g1)** on a `1` toggled **I** to `0` (Trajectory H06, Step 2).  
- Clicking **E (g1)** on a `1` toggled **E** to `0` and **H** (directly below E) to `1` (Trajectory H06, Step 3).  

**Rule:**  
When a `1` is clicked on a **g1** cell, it triggers a self-toggle and the **cell directly below**.  

**Application:**  
- Identify the clicked **g1** cell's value.  
- If `1`, [reuse skill: toggle-cell-value | when: cell is clicked | provides: invert cell value] and toggle the cell directly below (if within bounds).  
- If `0`, the effect is **untested** (no observations for this case).  

---

## Glyph g2
**Evidence:**  
- Clicking **G (g2)** on a `0` toggled **G** to `1` (Trajectory H06, Step 1).  
- Clicking **G (g2)** on a `1` toggled **G** to `0` (Trajectory H06, Step 5).  

**Rule:**  
Clicking a **g2** cell **always triggers a self-toggle**, regardless of its previous value (`0` or `1`).  

**Application:**  
- [reuse skill: toggle-cell-value | when: cell is clicked | provides: invert cell value]  
- No effect on neighbors.  

---

## Glyph g3
**Evidence:**  
- Clicking **A (g3)** on a `1` toggled **A**, **B** (right), and **D** (below) to `0` (Trajectory H06, Step 4).  

**Rule:**  
When a `1` is clicked on a **g3** cell, it triggers a self-toggle, the **cell to the right**, and the **cell below**. Out-of-bound cells are ignored.  

**Application:**  
- Identify the clicked **g3** cell's value.  
- If `1`, [reuse skill: toggle-cell-value | when: cell is clicked | provides: invert cell value], toggle the cell to the right, and toggle the cell below (if within bounds).  
- If `0`, the effect is **untested** (no observations for this case).  

---

## Unresolved Cases
- **g1** and **g3** rules are **conditional** on the clicked cell's value (`0` or `1`). Only `1` cases are observed.  
- **g2** rules are confirmed for all values.  
- No evidence for chained effects or interactions between glyphs.
