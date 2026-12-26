---
name: state-prediction-p02-h16
description: |
  Provisional Skill for Instance P02
---

### Provisional Skill for Instance P02

#### Glyph g1
**Observations**:  
- Clicking **H** (g1, initial value 1) toggled it to 0 (Trajectory H16, Step 1).  
- Clicking **A** (g1, initial value 0) toggled it to 1 (Trajectory H16, Step 2).  
- Clicking **A** (g1, initial value 1) toggled it back to 0 (Trajectory H16, Step 3).  

**Rule**:  
When a **g1** cell is clicked, it toggles its own value (0 ↔ 1). Neighbor effects are handled by [reuse skill: glyph-state-conditional-toggle | when: g1 click | provides: conditional neighbor toggles].

**Application**:  
To apply the rule for g1, check the cell’s current value. If it is 0, set it to 1; if it is 1, set it to 0. Use the shared capability to handle neighbor effects based on the original value.

---

#### Glyph g3  
**Observations**:  
- Clicking **B** (g3, initial value 0) toggled it to 1 (Trajectory H16, Step 4).  
- Clicking **B** (g3, initial value 1) toggled it back to 0 (Trajectory H16, Step 5).  

**Rule**:  
When a **g3** cell is clicked, it toggles its own value (0 ↔ 1). Neighbor effects are handled by [reuse skill: glyph-state-conditional-toggle | when: g3 click | provides: conditional neighbor toggles].

**Application**:  
To apply the rule for g3, check the cell’s current value. If it is 0, set it to 1; if it is 1, set it to 0. Use the shared capability to handle neighbor effects based on the original value.

---

#### Glyph g2  
**Observations**:  
No **g2** cells were clicked in the provided trajectory (buttons **C**, **D**, and **E** are g2, but they were not interacted with).  

**Rule**:  
**No evidence** is available in this trajectory to determine the transition rule for **g2**. Further observations involving g2 clicks are required to infer its behavior.  

**Application**:  
Cannot be determined from the given data.  

---

### Summary  
- **g1** and **g3** toggle their own value on click, with neighbor effects managed by the shared capability.  
- **g2** remains undetermined due to lack of interaction in the provided trajectory.  
- The rules apply independently of the goal and remaining clicks, with changes applied simultaneously using the original board state.  

**Uncertainty**: The absence of g2 interactions means its rule cannot be confirmed. Other trajectories involving g2 clicks would be needed to establish its behavior.
