---
name: state-prediction-p07-h03
description: |
  Skill for Instance P07
---

# Skill for Instance P07

## Glyph g1
**Observations**:  
- Clicking **g1** on a **0** (e.g., button G in step 2) toggles the cell to **1**.  
- Clicking **g1** on a **1** (e.g., button I in step 3) toggles the cell to **0**.  
- No neighboring cells are affected in these cases.  

**Inference**:  
For **g1**, clicking a cell toggles its value (0 → 1 or 1 → 0) **regardless of its original state**. No evidence supports neighbor interactions in this trajectory.  

**Application**:  
[reuse skill: cell-self-toggle | when: g1 cell clicked | provides: toggle cell value (0↔1) without affecting neighbors]

---

## Glyph g2
**Observations**:  
- Clicking **g2** on a **1** (e.g., button F in step 1, button A in step 4) toggles the cell to **0**.  
- No neighboring cells are affected in these cases.  

**Inference**:  
For **g2**, clicking a cell toggles its value (1 → 0) **only when the original value is 1**. The behavior for **g2** on **0** is untested in this trajectory.  

**Application**:  
[reuse skill: cell-self-toggle | when: g2 cell clicked | provides: toggle cell value (0↔1) without affecting neighbors]  
*Note: This assumes g2's behavior on 0 is consistent with the shared toggle rule, though untested in this trajectory.*

---

## Glyph g3
**Observations**:  
- No **g3** buttons are clicked in the trajectory (buttons B, D, E).  
- No data on how **g3** interacts with the board.  

**Inference**:  
**g3** rules are **untested** in this instance. Cannot infer behavior from the given trajectory.  

**Application**:  
No actionable rule derived for **g3**. Requires further testing.  

---

### Summary of Uncertainties  
- **g1** and **g2** now delegate to `cell-self-toggle` for value inversion.  
- **g3** remains untested.  
- The problem’s note about differing neighbor effects for same-glyph clicks is not confirmed by this data.  
- **g2** behavior on **0** is still untested but assumed consistent with the shared toggle rule.  

**Trajectory Cited**: H03 (steps 1–4).
