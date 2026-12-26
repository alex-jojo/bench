---
name: state-prediction-p10-h16
description: |
  Provisional Skill for Instance P10 with toggle-cell-value reuse
---

### Provisional Skill for Instance P10

#### **Glyph g1**
- **Observed Behavior**: 
  - Clicking a **g1 cell with value 1** triggers [reuse skill: toggle-cell-value | when: cell value is 1 | provides: toggle self]. 
  - Example: In step 2 of trajectory H16, clicking **B (g1, value 1)** changed B from 1 to 0.
- **Unobserved Cases**: 
  - No evidence for **g1 cells with value 0**. The rule for clicking a 0 is **unknown**.
- **Application**: 
  - When clicking a **g1 cell**, check its value. If it is **1**, delegate to [reuse skill: toggle-cell-value | when: cell value is 1 | provides: toggle self]. If it is **0**, the rule is **not determined** by this trajectory.

#### **Glyph g2**
- **Observed Behavior**: 
  - **No clicks on g2 cells** in trajectory H16. No evidence for transition rules.
- **Unobserved Cases**: 
  - All possible scenarios (clicking g2 on 0 or 1) are **untested**.
- **Application**: 
  - **No rule inferred** for g2. Further data is required to determine its behavior.

#### **Glyph g3**
- **Observed Behavior**: 
  - Clicking a **g3 cell with value 0** toggles **itself and its left neighbor** to 1. 
    - Example: In step 1 of H16, clicking **C (g3, value 0)** changed C (0→1) and B (0→1).
  - Clicking a **g3 cell with value 1** triggers [reuse skill: toggle-cell-value | when: cell value is 1 | provides: toggle self]. 
    - Example: In step 4 of H16, clicking **I (g3, value 1)** changed I (1→0).
- **Unobserved Cases**: 
  - No evidence for **g3 cells with value 0 at the leftmost column** (e.g., A or D). Boundary behavior for such cases is **unknown**.
- **Application**: 
  - When clicking a **g3 cell**, check its value. If **0**, toggle itself and left neighbor (if in bounds). If **1**, delegate to [reuse skill: toggle-cell-value | when: cell value is 1 | provides: toggle self].

---

### **Summary of Supported Rules**
- **g1**: Delegates self-toggle (value 1) to [reuse skill: toggle-cell-value]. Rule for 0 is **undetermined**.
- **g2**: **No rules** inferred due to lack of interaction in H16.
- **g3**: Toggles itself and left neighbor (if present) when clicked on 0; delegates self-toggle (value 1) to [reuse skill: toggle-cell-value | when: cell value is 1 | provides: toggle self].

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check its pre-click value** (0 or 1).
3. **Apply the corresponding rule**:
   - **g1**: Delegate to [reuse skill: toggle-cell-value | when: cell value is 1 | provides: toggle self] if value was 1.
   - **g3**: Toggle self and left neighbor (if in bounds) if value was 0; delegate to [reuse skill: toggle-cell-value | when: cell value is 1 | provides: toggle self] if value was 1.
   - **g2**: **No rule**—requires additional data.
4. **Clip changes at board boundaries** and apply updates simultaneously using the original board state.
