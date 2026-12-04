---
name: state-prediction-p06-h20
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g1 Transition Rule  
**Observations:**  
- Clicking **E (g1)** (value 1) toggles **E**, **F** (right), and **H** (below).  
- Clicking **G (g1)** (value 0) toggles **G** and **H** (right).  

**Rule:**  
When clicking a **g1** cell, toggle:  
- The clicked cell itself.  
- The cell to the **right** (if it exists).  
- The cell **below** (if it exists).  

**Application:**  
For a g1 cell at position (r, c):  
- Toggle (r, c).  
- Toggle (r, c+1) if c+1 ≤ columns.  
- Toggle (r+1, c) if r+1 ≤ rows.  

---

## Glyph g2 Transition Rule  
**Observations:**  
- Clicking **H (g2)** (value 1) toggles **H**, **E** (above), and **G** (left).  
- Clicking **A (g2)** (value 1) toggles **A** only (no above or left).  
- Clicking **A (g2)** (value 0) toggles **A** only.  

**Rule:**  
When clicking a **g2** cell:  
- Always toggle the clicked cell itself.  
- **If the clicked cell is 1 before the click**, additionally toggle:  
  - The cell **above** (if it exists).  
  - The cell **to the left** (if it exists).  

**Application:**  
For a g2 cell at position (r, c):  
- Toggle (r, c).  
- If the cell's value is **1 before the click**, also toggle:  
  - (r-1, c) if r-1 ≥ 1.  
  - (r, c-1) if c-1 ≥ 1.  

---

## Glyph g3 Transition Rule  
**Observations:**  
- Clicking **D (g3)** (value 1) toggles **D** only.  

**Rule:**  
When clicking a **g3** cell, toggle **only the clicked cell itself**.  

**Application:**  
For a g3 cell at position (r, c):  
- Toggle (r, c) only.  

---

## Unresolved Cases  
- **g3** has only one observed example. No evidence confirms or rules out additional conditions (e.g., toggling neighbors based on cell value).  
- **g2** rules are inferred from two distinct scenarios (clicking 1 and 0 values), but further data could refine this.  
- **g1** rules are consistent with observed transitions, but boundary behavior (e.g., clicking a cell at the bottom-right corner) is untested.  

**Note:** Rules apply to all boards, but edge cases (e.g., cells at grid boundaries) must be handled by clipping to the board.
