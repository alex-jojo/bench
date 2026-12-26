---
name: state-prediction-p05-h16
description: |
  Provisional Skill for Instance P05
---

# Provisional Skill for Instance P05

## Glyph g1 Transition Rule
**Observations:**  
- In trajectory H16, clicking H (g1, 0) toggles H and G (left neighbor).  
- No evidence for g1 when clicked on 1.  

**Rule:**  
When a **g1** cell is clicked:  
- If the cell is **0**, toggle itself and the **left neighbor** (if it exists).  
- If the cell is **1**, **untested** (no observed data).  

**Application:**  
- Clicking a g1 cell at position (row, column) with value 0 toggles itself and the cell at (row, column-1).  
- Do not trigger chained clicks or apply changes beyond the board boundaries.

---

## Glyph g2 Transition Rule  
**Observations:**  
- In trajectory H16:  
  - Clicking C (g2, 1) toggles C and B (left neighbor).  
  - Clicking A (g2, 0) toggles only A (no left neighbor exists).  

**Rule:**  
When a **g2** cell is clicked:  
- If the cell is **0**, toggle **only itself**.  
- If the cell is **1**, toggle itself and the **left neighbor** (if it exists).  

**Application:**  
- Clicking a g2 cell at position (row, column):  
  - If value is 0: toggle only itself.  
  - If value is 1: toggle itself and (row, column-1).  
- Clip at board boundaries (e.g., column 1 has no left neighbor).  

---

## Glyph g3 Transition Rule  
**Observations:**  
- In trajectory H16:  
  - Clicking E (g3, 0) toggles E and F (right neighbor).  
  - Clicking D (g3, 1) toggles D and E (left neighbor).  

**Rule:**  
When a **g3** cell is clicked:  
- If the cell is **0**, toggle itself and the **right neighbor** (if it exists).  
- If the cell is **1**, toggle itself and the **left neighbor** (if it exists).  

**Application:**  
- Clicking a g3 cell at position (row, column):  
  - If value is 0: toggle itself and (row, column+1).  
  - If value is 1: toggle itself and (row, column-1).  
- Clip at board boundaries (e.g., column 3 has no right neighbor).  

---

## Unresolved Cases  
- **g1 when clicked on 1**: No observed data.  
- **g2/g3 when clicked on 0 or 1 in edge positions**: Rules are consistent with observations but require further testing for edge cases (e.g., column 1 for g2/g3).  

**Note:** These rules are derived from trajectory H16 and apply to the original board state. Changes are applied simultaneously and clipped at boundaries.
