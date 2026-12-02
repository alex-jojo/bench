---
name: state-prediction-p05-h16
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with g2-toggle reuse
---

### Skill: Transition Rules for Glyphs g1, g2, g3

---

#### **Glyph g1**  
**Rule**: Clicking a g1 cell toggles itself **if it is 0**.  
**Evidence**:  
- **Step 4**: Clicking H (g1, state 0) toggled itself (from 0 → 1).  
- **Uncertainty**: No data exists for g1 cells in state 1. The rule for state 1 (e.g., toggling neighbors) is untested.  

**Application**:  
- If a g1 cell is 0, clicking it flips its state.  
- If a g1 cell is 1, the effect is **unknown** (no observed transitions).  

---

#### **Glyph g2**  
**Rule**: [reuse skill: state-prediction-p05-g2-toggle | when: clicking a g2 cell (A, C, G) | provides: toggles g2 cell regardless of state]  
After toggling itself, the following applies:  
- If state is **1**, toggle the **left neighbor**.  
- If state is **0**, toggle the **right neighbor**.  
**Evidence**:  
- **Step 2**: Clicking C (g2, state 1) toggled itself (1 → 0) and its left neighbor B (1 → 0).  
- **Step 3**: Clicking A (g2, state 0) toggled itself (0 → 1) and its right neighbor B (0 → 1).  
- **Boundary Case**: For edge cells (e.g., A, C), only valid neighbors (left/right) are affected.  

**Application**:  
- For a g2 cell:  
  - After toggling itself, if state is **1**, toggle the **left neighbor**.  
  - If state is **0**, toggle the **right neighbor**.  

---

#### **Glyph g3**  
**Rule**: Clicking a g3 cell toggles itself **and its right neighbor**, regardless of its state.  
**Evidence**:  
- **Step 1**: Clicking E (g3, state 0) toggled itself (0 → 1) and its right neighbor F (1 → 0).  
- **Step 5**: Clicking D (g3, state 1) toggled itself (1 → 0) and its right neighbor E (1 → 0).  
- **Boundary Case**: For edge cells (e.g., D), only valid neighbors (right) are affected.  

**Application**:  
- For a g3 cell:  
  - Always toggle itself and the **right neighbor** (if within bounds).  

---

### **Unresolved Cases**  
- **g1 state 1**: No observed transitions. The rule for g1 cells in state 1 is **untested** and could involve toggling neighbors or other patterns.  
- **Boundary Effects**: For glyphs with edge cells (e.g., A, C, D, G, I), the rules assume valid neighbors. If a cell has no right/left neighbor, the rule applies only to the cell itself.  

### **Example Prediction**  
**Scenario**: Clicking a g2 cell in state 1 (e.g., C).  
**Outcome**: [reuse skill: state-prediction-p05-g2-toggle] toggles itself (1 → 0), then toggles the left neighbor (B).  

**Scenario**: Clicking a g3 cell in state 0 (e.g., I).  
**Outcome**: Toggles itself (0 → 1) and the right neighbor (none, since I is the last column), so only toggles itself.
