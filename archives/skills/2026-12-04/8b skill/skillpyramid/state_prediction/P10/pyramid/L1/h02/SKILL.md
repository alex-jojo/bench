---
name: state-prediction-p10-h02
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3 with Reused Toggle Operation
---

### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**: Clicking a g1 cell toggles itself, regardless of its state (0 or 1). Neighbors are unaffected.  
**Evidence**:  
- Clicking **H** (g1, state 1) toggled itself from 1 → 0.  
- Clicking **B** (g1, state 0) toggled itself from 0 → 1.  
**Applicability**: Always toggles the clicked cell. No neighbor effects.  
**Unresolved**: No evidence of neighbor interactions for g1.  

---

#### **Glyph g2**  
**Rule**:  
- If the clicked g2 cell is **1**, toggle itself and the **right neighbor**.  
- If the clicked g2 cell is **0**, toggle itself only.  
**Evidence**:  
- Clicking **E** (g2, state 1) toggled itself (1 → 0) and the right neighbor **F** (0 → 1).  
- Clicking **G** (g2, state 0) toggled itself (0 → 1) only.  
**Applicability**: Depends on the state of the clicked cell.  
**Unresolved**: No evidence of other neighbor interactions (e.g., left, up, down).  

---

#### **Glyph g3**  
**Rule**:  
- If the clicked g3 cell is **1**, toggle itself, left neighbor, and down neighbor.  
- If the clicked g3 cell is **0**, toggle itself only.  
**Evidence**:  
- Clicking **C** (g3, state 1) toggled itself (1 → 0), left neighbor **B** (1 → 0), and down neighbor **D** (1 → 0).  
- Clicking **A** (g3, state 1) toggled itself (1 → 0) but **did not toggle** the down neighbor **D** (1 → 1).  
**Applicability**: Depends on the state and position of the clicked cell.  
**Unresolved**: Conflicting evidence for **A** (no toggle of down neighbor **D**), suggesting possible position-dependent exceptions.  

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the state** (0 or 1) of the clicked cell **before** the click.  
3. **Apply the rule** for the glyph and state:  
   - **g1**: [reuse skill: toggle-cell-value | when: clicked cell is g1 | provides: toggles cell]  
   - **g2**:  
     - If state is 1: [reuse skill: toggle-cell-value | when: clicked cell is g2 and state is 1 | provides: toggles cell] and toggle the right neighbor.  
     - If state is 0: [reuse skill: toggle-cell-value | when: clicked cell is g2 and state is 0 | provides: toggles cell].  
   - **g3**:  
     - If state is 1: [reuse skill: toggle-cell-value | when: clicked cell is g3 and state is 1 | provides: toggles cell], left neighbor, and down neighbor.  
     - If state is 0: [reuse skill: toggle-cell-value | when: clicked cell is g3 and state is 0 | provides: toggles cell].  
4. **Clip at boundaries** (e.g., no left neighbor for **A**, no down neighbor for **I**).  
5. **Apply changes simultaneously** using the original board state.  

### Unresolved Cases  
- **g3** behavior for **A** (top-left corner): Why did **D** remain unchanged in step 4? This may indicate position-dependent rules or exceptions not captured in the provided data.  
- **g1** and **g2** neighbor interactions: No evidence of other neighbor toggles, but rules assume only specific neighbors (e.g., right for g2, left/down for g3).  

This skill is derived from the given trajectory and applies to the observed patterns. Further testing on new boards would refine the rules.
