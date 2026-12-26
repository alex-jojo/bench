---
name: state-prediction-p10-h17
description: |
  Skill for Instance P10
---

# Skill for Instance P10

## Glyph g1 Transition Rule
**Observations:**  
- Clicking button **B** (glyph g1) when it was `0` toggled it to `1`.  
- No other cells changed in this step.  

**Rule:**  
Clicking a **g1** button triggers:  
[reuse skill: toggle-cell-value | when: any click | provides: toggle clicked cell's value (0 ↔ 1)]  
No additional changes occur.  

**Evidence:**  
Trajectory **H17**, step 1:  
- Before: `B=0`  
- After: `B=1`  
- No other changes.  

**Unresolved Cases:**  
- No evidence for clicking a **g1** button when it is `1`.  

---

## Glyph g2 Transition Rule  
**Observations:**  
- Clicking **F** (glyph g2) when it was `1` toggled it to `0`.  
- Clicking **G** (glyph g2) when it was `1` toggled it to `0` and also toggled **H** (cell to the right) from `0` to `1`.  

**Rule:**  
Clicking a **g2** button triggers:  
[reuse skill: toggle-cell-value | when: any click | provides: toggle clicked cell's value (0 ↔ 1)]  
If the clicked cell was `1`, also toggle the cell to the **right** (if within bounds).  

**Evidence:**  
Trajectory **H17**, steps 3–4:  
- Step 3: `F=1` → `F=0` (no right neighbor).  
- Step 4: `G=1` → `G=0`, and `H=0` → `H=1` (right neighbor exists).  

**Unresolved Cases:**  
- No evidence for clicking a **g2** button when it is `0`.  

---

## Glyph g3 Transition Rule  
**Observations:**  
- Clicking **C** (glyph g3) when it was `0` toggled it to `1`.  
- Clicking **I** (glyph g3) when it was `1` toggled it to `0` and also toggled **H** (cell to the left) from `1` to `0`.  

**Rule:**  
Clicking a **g3** button triggers:  
[reuse skill: toggle-cell-value | when: any click | provides: toggle clicked cell's value (0 ↔ 1)]  
If the clicked cell was `1`, also toggle the cell to the **left** (if within bounds).  

**Evidence:**  
Trajectory **H17**, steps 2–5:  
- Step 2: `C=0` → `C=1` (no left neighbor).  
- Step 5: `I=1` → `I=0`, and `H=1` → `H=0` (left neighbor exists).  

**Unresolved Cases:**  
- No evidence for clicking a **g3** button when it is `0` in a position with a left neighbor.  

---

## Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check its value (0 or 1)** before the click.  
3. **Apply the rule for that glyph**:  
   - **g1**: [reuse skill: toggle-cell-value | when: any click | provides: toggle clicked cell's value (0 ↔ 1)]  
   - **g2**: [reuse skill: toggle-cell-value | when: any click | provides: toggle clicked cell's value (0 ↔ 1)] and toggle the cell to the right (if within bounds) **only if** the clicked cell was `1`.  
   - **g3**: [reuse skill: toggle-cell-value | when: any click | provides: toggle clicked cell's value (0 ↔ 1)] and toggle the cell to the left (if within bounds) **only if** the clicked cell was `1`.  
4. **Clip changes at board boundaries** (e.g., no effect beyond edges).  
5. **Apply all changes simultaneously** using the original board state.  

**Limitations:**  
- Rules are inferred from a single trajectory.  
- No evidence for **g1** when it is `1` or **g2/g3** when they are `0` in positions with neighbors.
