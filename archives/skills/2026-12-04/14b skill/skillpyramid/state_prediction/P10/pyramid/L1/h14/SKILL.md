---
name: state-prediction-p10-h14
description: |
  Skill for Instance P10 with toggle-cell-value reuse
---

# Skill for Instance P10

## Glyph g1
**Rule:** Clicking a g1 cell when its value is **0** toggles it to **1**.  
**Evidence:**  
- Clicking D (initial value 0) in step 3 of trajectory H14 changed D from 0 → 1.  
- Clicking H (initial value 0) in step 4 of H14 changed H from 0 → 1.  
**Unresolved:** No observations of g1 cells clicked when their value is **1**.  

**Application:**  
- If a g1 cell is **0**, [reuse skill: toggle-cell-value | when: cell value is 0 | provides: toggle to 1].  
- If a g1 cell is **1**, the effect is **untested** and **unknown**.  

---

## Glyph g2
**Rule:** Clicking a g2 cell when its value is **1** toggles it to **0** and toggles the cell **immediately to the right** (if in bounds) to **1**.  
**Evidence:**  
- Clicking E (initial value 1) in step 1 of H14 changed E from 1 → 0 and F from 0 → 1.  
- Clicking F (initial value 1) in step 6 of H14 changed F from 1 → 0 (no cell to the right, so only F toggled).  
**Unresolved:** No observations of g2 cells clicked when their value is **0**.  

**Application:**  
- If a g2 cell is **1**, [reuse skill: toggle-cell-value | when: cell value is 1 | provides: toggle to 0], then toggle the cell to the right (if in bounds) to **1**.  
- If a g2 cell is **0**, the effect is **untested** and **unknown**.  

---

## Glyph g3
**Rule:** Clicking a g3 cell when its value is **0** toggles it to **1**.  
**Evidence:**  
- Clicking A (initial value 0) in step 2 of H14 changed A from 0 → 1.  
- Clicking I (initial value 0) in step 5 of H14 changed I from 0 → 1.  
**Unresolved:** No observations of g3 cells clicked when their value is **1**.  

**Application:**  
- If a g3 cell is **0**, [reuse skill: toggle-cell-value | when: cell value is 0 | provides: toggle to 1].  
- If a g3 cell is **1**, the effect is **untested** and **unknown**.  

---

## Notes
- All changes are applied **simultaneously** using the **original board state** before the click.  
- **Boundary clipping** is enforced (e.g., no cell to the right of column 3).  
- Rules are **glyph-specific** and **value-dependent** (0 vs. 1).  
- **Unresolved cases** (e.g., g1/g2/g3 clicked on 1, 0) are **not ruled out** but **lack evidence**.  
- This skill is derived from **trajectory H14** and applies to **other boards** with the same glyphs.
