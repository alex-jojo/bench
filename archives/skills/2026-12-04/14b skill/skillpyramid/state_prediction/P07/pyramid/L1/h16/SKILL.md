---
name: state-prediction-p07-h16
description: |
  Skill for Instance P07 with cell-self-toggle reuse
---

# Skill for Instance P07

## Glyph g1
**Observations**: Only one click of a g1 button (button I) was recorded. When clicked, it toggles itself from 0 to 1.  
**Supported Rule**: [reuse skill: cell-self-toggle | when: g1 cell clicked | provides: toggle clicked cell only]  
**Uncertainty**: No data on clicking a g1 button when it is 1. The rule may depend on the cell's state, but this cannot be confirmed from the trajectory.  
**Evidence**: Step 2 of trajectory H16 (clicking I: 0 → 1).

---

## Glyph g2
**Observations**:  
- Clicking a g2 button (e.g., H) when it is **0** toggles itself and the cell to its **right** (if exists).  
- Clicking a g2 button when it is **1** [reuse skill: cell-self-toggle | when: g2 cell is 1 | provides: toggle clicked cell only].  
**Supported Rule**:  
- If the clicked cell is **0**, toggle itself and the cell to the **right** (if within bounds).  
- If the clicked cell is **1**, [reuse skill: cell-self-toggle | when: g2 cell is 1 | provides: toggle clicked cell only].  
**Evidence**:  
- Step 4 (clicking H: 0 → 1 and I: 1 → 0).  
- Step 7 (clicking H: 1 → 0, no change to other cells).  
- Step 5 (clicking F: 0 → 1, no right neighbor, so only toggle itself).

---

## Glyph g3
**Observations**:  
- Clicking a g3 button when it is **0** [reuse skill: cell-self-toggle | when: g3 cell is 0 | provides: toggle clicked cell only].  
- Clicking a g3 button when it is **1** toggles itself and the cell to its **left** (if exists).  
**Supported Rule**:  
- If the clicked cell is **0**, [reuse skill: cell-self-toggle | when: g3 cell is 0 | provides: toggle clicked cell only].  
- If the clicked cell is **1**, toggle itself and the cell to the **left** (if within bounds).  
**Evidence**:  
- Step 1 (clicking D: 0 → 1, no left neighbor, so only toggle itself).  
- Step 3 (clicking B: 1 → 0 and A: 0 → 1).  
- Step 6 (clicking D: 1 → 0, no left neighbor, so only toggle itself).

---

## Application Procedure
1. **Identify the glyph** of the clicked button.  
2. **Check the cell's state** (0 or 1) before the click.  
3. **Apply the rule** for the glyph:  
   - **g1**: [reuse skill: cell-self-toggle | when: g1 cell clicked | provides: toggle clicked cell only].  
   - **g2**:  
     - If the clicked cell is **0**, toggle itself and the cell to the **right** (if exists).  
     - If the clicked cell is **1**, [reuse skill: cell-self-toggle | when: g2 cell is 1 | provides: toggle clicked cell only].  
   - **g3**:  
     - If the clicked cell is **0**, [reuse skill: cell-self-toggle | when: g3 cell is 0 | provides: toggle clicked cell only].  
     - If the clicked cell is **1**, toggle itself and the cell to the **left** (if within bounds).  
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1, no right neighbor for column 3).  
5. **Apply all changes simultaneously** using the original board state.  

**Unresolved Case**: The behavior of g1 when the cell is 1 is untested. No evidence rules out the possibility of additional changes.
