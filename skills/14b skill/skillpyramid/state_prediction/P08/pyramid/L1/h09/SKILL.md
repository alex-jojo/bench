---
name: state-prediction-p08-h09
description: |
  Skill for Instance P08 with toggling delegation
---

# Skill for Instance P08

## Glyph g1
**Rule**:  
Clicking a **g1** cell that is **0** before the click [reuse skill: toggle-cell-value | when: cell is 0 | provides: toggle cell value] and toggles the **cell directly below**. If the cell is **1**, the effect is **not observed** in this trajectory (no data).

**Supporting Evidence**:  
- In trajectory **H09**, clicking **B (g1)** (value 0) toggled **B** and **E** (cell below).  
- No evidence for g1 clicks on 1 (e.g., no steps where a g1 cell was 1 and clicked).

**Application**:  
When a g1 cell is 0, toggle itself (via [reuse skill: toggle-cell-value]) and the cell directly below (if in bounds). If the cell is 1, the effect is **unknown**.

---

## Glyph g2  
**Rule**:  
Clicking a **g2** cell that is **0** before the click [reuse skill: toggle-cell-value | when: cell is 0 | provides: toggle cell value]. If the cell is **1**, the effect is **not observed** (no data).

**Supporting Evidence**:  
- In trajectory **H09**, clicking **G (g2)** (value 0) toggled **G** only.  
- Clicking **C (g2)** (value 0) toggled **C** only.  
- No evidence for g2 clicks on 1.

**Application**:  
When a g2 cell is 0, [reuse skill: toggle-cell-value | when: cell is 0 | provides: toggle cell value]. If the cell is 1, the effect is **unknown**.

---

## Glyph g3  
**Rule**:  
Clicking a **g3** cell that is **0** before the click [reuse skill: toggle-cell-value | when: cell is 0 | provides: toggle cell value] and toggles the **cell to the right**. If the cell is **1**, [reuse skill: toggle-cell-value | when: cell is 1 | provides: toggle cell value].

**Supporting Evidence**:  
- In trajectory **H09**, clicking **A (g3)** (value 0) toggled **A** and **B** (cell to the right).  
- Clicking **H (g3)** (value 0) toggled **H** and **I** (cell to the right).  
- Clicking **H (g3)** again (value 1) toggled **H** only (no change to I).  

**Application**:  
When a g3 cell is 0, [reuse skill: toggle-cell-value | when: cell is 0 | provides: toggle cell value] and toggle the cell to the right (if in bounds). If the cell is 1, [reuse skill: toggle-cell-value | when: cell is 1 | provides: toggle cell value].

---

### Notes on Uncertainty  
- **g1** and **g2** rules for **1**-valued cells are **untested** in this trajectory.  
- **g3** rules for **1**-valued cells are **confirmed** via the double-click on H.  
- All transitions apply **simultaneously** using the **original board state**, with no chained effects.
