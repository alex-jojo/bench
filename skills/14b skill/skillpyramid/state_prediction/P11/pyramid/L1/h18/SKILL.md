---
name: state-prediction-p11-h18
description: |
  Skill for Instance P11 with shared self-toggle capability
---

# Skill for Instance P11

## Glyph g1 Rules
**Evidence:**  
- Clicking g1 (F, G) when it was `0` flipped the cell to `1` and the **down neighbor** (e.g., I when F was clicked). For example, clicking F (0) caused I (0) to become 1.  
- Clicking g1 when it was `1` (e.g., G in step 4) flipped the cell to `0` with **no neighbor changes**.  

**Application:**  
- If the clicked g1 cell is `0`:  
  - [reuse skill: cell-toggle-self | when: any click | provides: toggle clicked cell's value]  
  - Flip the **down neighbor** (if within bounds) based on its original value:  
    - If neighbor was `0`, it becomes `1`.  
    - If neighbor was `1`, behavior is **untested**.  
- If the clicked g1 cell is `1`:  
  - [reuse skill: cell-toggle-self | when: any click | provides: toggle clicked cell's value]  
  - No neighbor changes.  

**Unresolved:** Neighbor behavior for g1 when clicked on `0` and neighbor is `1` is **untested**.

---

## Glyph g2 Rules  
**Evidence:**  
- Clicking g2 (C, D, E) when it was `0` flipped the cell to `1` with **no neighbor changes** (e.g., D in step 1, E in step 4).  

**Application:**  
- If the clicked g2 cell is `0`:  
  - [reuse skill: cell-toggle-self | when: any click | provides: toggle clicked cell's value]  
  - No neighbor changes.  
- If the clicked g2 cell is `1`:  
  - [reuse skill: cell-toggle-self | when: any click | provides: toggle clicked cell's value]  
  - **No evidence** in this trajectory. Behavior is **unknown**.  

**Unresolved:** Effect of clicking g2 when the cell is `1` is **untested**.

---

## Glyph g3 Rules  
**Evidence:**  
- **No clicks** on g3 (A, H, I) in this trajectory.  

**Application:**  
- [reuse skill: cell-toggle-self | when: any click | provides: toggle clicked cell's value]  
- **No evidence** to determine rules for g3. Behavior is **unknown**.  

**Unresolved:** All rules for g3 are **untested**.  

---

### Summary  
- **g1** rules are partially confirmed (clicking `0` affects down neighbor; clicking `1` affects only self).  
- **g2** rules are confirmed only for `0` (no neighbor changes).  
- **g3** has **no data** from this trajectory.  
- **Shared self-toggle behavior** now delegated to `cell-toggle-self` skill.  
- Apply rules using original board state and clip at boundaries. Do not assume untested conditions.
