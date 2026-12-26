---
name: state-prediction-p11-h07
description: |
  Skill: State Transition Rules for Glyphs g1, g2, g3 with Reused Self-Toggle
---

### Skill: State Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Observation**: Clicking g1 on a **1** flips the cell to **0** (e.g., step 2: clicking F (g1) on 1 → 0).  
- **Uncertainty**: No instances of g1 clicked on **0** are observed in the trajectory.  
- **Application**: When a g1 cell is clicked and its value is **1**, use [reuse skill: cell-toggle-self | when: clicked on 1 | provides: toggle cell value]. No neighbors are affected.  

---

#### **Glyph g2**
- **Observation 1**: Clicking g2 on a **1** flips the cell to **0** (e.g., step 3: clicking E (g2) on 1 → 0).  
- **Observation 2**: Clicking g2 on a **1** **does not** change the cell (e.g., step 6: clicking C (g2) on 1 → no change).  
- **Uncertainty**: The conflicting outcomes suggest the rule may depend on **neighbor values** or **position**. For example, clicking E (g2) affected F (neighbor), while clicking C (g2) did not.  
- **Application**: When a g2 cell is clicked on **1**, use [reuse skill: cell-toggle-self | when: clicked on 1 | provides: toggle cell value]. Neighbor interactions are handled separately.  

---

#### **Glyph g3**
- **Observation**: Clicking g3 on **0** or **1** flips the cell (e.g., step 1: I (g3) 0→1; step 5: I (g3) 1→0).  
- **Uncertainty**: No neighbor changes observed for g3.  
- **Application**: When a g3 cell is clicked, use [reuse skill: cell-toggle-self | when: clicked | provides: toggle cell value]. No neighbors are affected.  

---

### **Summary of Rules**
- **g1**: Use [reuse skill: cell-toggle-self | when: clicked on 1 | provides: toggle cell value].  
- **g2**: Use [reuse skill: cell-toggle-self | when: clicked on 1 | provides: toggle cell value].  
- **g3**: Use [reuse skill: cell-toggle-self | when: clicked | provides: toggle cell value].  

**Unresolved Cases**:  
- g2's behavior when clicked on **1** (e.g., step 6: C (g2) 1→1).  
- g1's behavior when clicked on **0**.  

**Cited Trajectory**: H07 (steps 2, 3, 5, 6).
