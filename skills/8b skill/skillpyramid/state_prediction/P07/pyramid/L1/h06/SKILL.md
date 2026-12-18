---
name: state-prediction-p07-h06
description: |
  Skill: Transition Rules for Glyphs g2 and g3 with basic-flip delegation
---

### Skill: Transition Rules for Glyphs g2 and g3

#### **Glyph g2 (Buttons: A, F, H)**
- **Rule**: When a g2 cell is clicked and its original value is **1**, [reuse skill: state-prediction-p07-basic-flip | when: clicked g2 cell is 1 | provides: flip cell], then flip its **right neighbor**.  
  - **Evidence**:  
    - **Step 3**: Clicking H (g2, value 1) flipped H (1→0) and I (1→0).  
    - **Step 4**: Clicking A (g2, value 1) flipped A (1→0) and B (1→0).  
  - **Uncertainty**: No evidence for g2 behavior when the clicked cell is 0.  

#### **Glyph g3 (Buttons: B, D, E)**
- **Rule**: When a g3 cell is clicked and its original value is **1**, [reuse skill: state-prediction-p07-basic-flip | when: clicked g3 cell is 1 | provides: flip cell], then flip its **left neighbor**.  
  - **Evidence**:  
    - **Step 1**: Clicking E (g3, value 1) flipped E (1→0) and D (0→1).  
    - **Step 2**: Clicking D (g3, value 1) flipped D (1→0). **C (left neighbor)** was 0 but remained 0, suggesting the rule may not apply universally or may depend on additional conditions.  
  - **Uncertainty**: The inconsistency in Step 2 (C not flipping) raises questions about whether the rule applies to all g3 cells or depends on neighbor states.  

---

### **Application Procedure**  
1. **For g2**:  
   - If a g2 cell is clicked and its value is **1**, [reuse skill: state-prediction-p07-basic-flip | when: clicked g2 cell is 1 | provides: flip cell], then flip its **right neighbor**.  
   - If the value is **0**, assume the rule does not apply (no evidence).  

2. **For g3**:  
   - If a g3 cell is clicked and its value is **1**, [reuse skill: state-prediction-p07-basic-flip | when: clicked g3 cell is 1 | provides: flip cell], then flip its **left neighbor**.  
   - If the value is **0**, assume the rule does not apply (no evidence).  

3. **For g1**:  
   - No actionable rule derived from the trajectory.  

---

### **Unresolved Cases**  
- **g3 Rule Inconsistency**: Step 2 suggests the rule may not always apply (C did not flip).  
- **g1 Behavior**: No observable transitions for g1 cells.  
- **Boundary Conditions**: Rules assume cells have neighbors; edge cells may behave differently (e.g., A has no left neighbor).
