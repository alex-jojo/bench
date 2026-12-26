---
name: state-prediction-p08-h07
description: |
  Skill for Instance P08 with atomic toggle reuse
---

# Skill for Instance P08

## Glyph g1
**Observations:**  
- Clicking g1 (buttons B, E) toggles the cell's value (1↔0) without affecting neighbors.  
  - Step 1: Click E (1→0)  
  - Step 2: Click B (0→1)  
  - Step 3: Click E (1→0)  

**Rule:**  
Clicking a g1 cell toggles its value (1↔0), with no effect on other cells.  

**Application:**  
When a g1 cell is clicked, [reuse skill: toggle-cell-value | when: any state | provides: toggle cell value].  

---

## Glyph g2  
**Observations:**  
- Clicking g2 (buttons D, G) when it is **1** flips it to **0**.  
  - Step 4: Click D (1→0)  

**Rule:**  
Clicking a g2 cell that is **1** flips it to **0**. When it is **0**, the effect is **untested** (no observed evidence).  

**Application:**  
If a g2 cell is **1** when clicked, [reuse skill: toggle-cell-value | when: cell is 1 | provides: toggle cell value]. If it is **0**, the behavior is **unknown**.  

---

## Glyph g3  
**Observations:**  
- Clicking g3 (buttons A, F, H) when it is **1** flips it to **0** and also flips the cell to its **immediate right** (if it exists).  
  - Step 5: Click F (1→0, no right neighbor)  
  - Step 6: Click A (1→0, flips right neighbor B from 1→0)  

**Rule:**  
Clicking a g3 cell that is **1** flips it to **0** and flips the cell to its **immediate right** (if it exists) to **0**. When it is **0**, the effect is **untested** (no observed evidence).  

**Application:**  
If a g3 cell is **1** when clicked:  
1. [reuse skill: toggle-cell-value | when: cell is 1 | provides: toggle cell value]  
2. If the cell to its **right** exists, flip it to **0** (additional rule).  
If the cell is **0**, the behavior is **unknown**.  

---

**Unresolved Cases:**  
- g2 and g3 behavior when clicked on **0** cells is **untested**.  
- No evidence of chained clicks or boundary clipping beyond observed steps.  

**Evidence Sources:**  
- Trajectory H07 steps 1–6.  
- Terminal reward confirms the goal was achieved using these rules.
