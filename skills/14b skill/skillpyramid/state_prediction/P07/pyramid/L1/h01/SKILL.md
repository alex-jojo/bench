---
name: state-prediction-p07-h01
description: |
  Provisional Skill for Instance P07
---

# Provisional Skill for Instance P07

## Glyph g1 (Cells C, G, I)
**Evidence:**  
- Clicking **I (g1)** when it was `1` toggled it to `0` (Step 1).  
- Clicking **G (g1)** when it was `1` toggled it to `0` (Step 3).  

**Rule:**  
[reuse skill: cell-self-toggle | when: clicked g1 cell | provides: toggle cell's value]

**Application:**  
Delegate to [reuse skill: cell-self-toggle | when: clicked g1 cell | provides: toggle cell's value].

---

## Glyph g3 (Cells B, D, E)  
**Evidence:**  
- Clicking **B (g3)** when it was `1` toggled it to `0` and its left neighbor **A** from `0` to `1` (Step 2).  
- Clicking **B (g3)** when it was `0` toggled it to `1` (Step 4).  

**Rule:**  
When a `g3` cell is clicked:  
- If its value is `1`, toggle itself and its **left neighbor** (if it exists).  
- If its value is `0`, [reuse skill: cell-self-toggle | when: clicked g3 cell with value 0 | provides: toggle cell's value].

**Application:**  
- Check the clicked `g3` cell’s value:  
  - If `1`, toggle the cell and its left neighbor (clip at board boundaries).  
  - If `0`, delegate to [reuse skill: cell-self-toggle | when: clicked g3 cell with value 0 | provides: toggle cell's value].  

---

### Notes  
- The rules for `g1` and `g3` are derived from the trajectory’s observed state changes.  
- The `g2` rule remains unknown due to lack of data.  
- All changes are applied simultaneously using the original board state.  
- Boundary clipping applies (e.g., no left neighbor for column 1).  
- This skill relies on [reuse skill: cell-self-toggle] for core cell-value inversion operations.

## Verification
- For **g1** and **g3** clicks with value `0`, confirm only the clicked cell's value has changed using [reuse skill: cell-self-toggle].  
- For **g3** clicks with value `1`, verify toggling matches the rule (self + left neighbor).  

## Constraints / Guardrails
- **g1** when clicked with value `1` (no evidence).  
- **g3** when clicked with value `1` in positions where the left neighbor is out of bounds (e.g., column 1).  
- Relies on [reuse skill: cell-self-toggle] for value inversion but does not handle neighbor interactions.
