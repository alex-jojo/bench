---
name: state-prediction-p08-h05
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1**  
[reuse skill: cell-flip-atomic | when: glyph g1 | provides: flip operation]  
**Evidence:**  
- **Step 2:** Clicking `I` (g1) when it was `1` flipped it to `0`.  
- **Step 4:** Clicking `I` (g1) when it was `0` flipped it to `1`.  
- **Neighbors:** No changes to adjacent cells (e.g., `H` or `G`) in these steps.  

#### **Glyph g2**  
[reuse skill: cell-flip-atomic | when: glyph g2 | provides: flip operation]  
**Evidence:**  
- **Step 1:** Clicking `C` (g2) when it was `0` flipped it to `1`.  
- **Step 3:** Clicking `G` (g2) when it was `1` flipped it to `0`.  
- **Step 5:** Clicking `C` (g2) when it was `1` flipped it to `0`.  
- **Neighbors:** No changes to adjacent cells (e.g., `B`, `D`, `H`, or `F`) in these steps.  

#### **Glyph g3**  
**Rule:** **Not determined by the trajectory.**  
**Evidence:**  
- No clicks on `g3` cells (`A`, `F`, `H`) are recorded in the trajectory.  
- The initial state of `g3` cells (`A=0`, `F=1`, `H=1`) and their neighbors are unchanged in all steps.  
- **Uncertainty:** Without observed clicks on `g3`, the rules for this glyph cannot be inferred from the given data.  

---

### Application Procedure  
1. **For g1 and g2:**  
   [reuse skill: cell-flip-atomic | when: glyph g1 or g2 | provides: flip operation]  
   - The cell's value flips (0→1, 1→0).  
   - No neighboring cells are modified.  

2. **For g3:**  
   - **No rules can be inferred** from the provided trajectory.  
   - Further observations or clicks on `g3` cells are required to determine its behavior.  

**Note:** The rules for g1 and g2 are consistent with the observed flips and lack of neighbor effects. The absence of g3 clicks in the trajectory prevents definitive rule inference.

---

### Verification  
- Confirm the clicked cell's value toggles (0→1 or 1→0).  
- Ensure no changes occur to adjacent cells.  

### Constraints / Guardrails  
- Applies only to cells with glyphs `g1`, `g2`, or `g3`.  
- Neighbors are clipped at board edges and not modified.  
- No neighbor-based rules or stencils are applied.  

### Output  
- The clicked cell's value is flipped (0↔1).  
- All other cells remain unchanged.
