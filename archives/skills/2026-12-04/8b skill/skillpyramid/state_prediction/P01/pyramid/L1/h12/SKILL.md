---
name: state-prediction-p01-h12
description: |
  Skill for Transition Rules of Glyphs g1, g2, and g3 with cell toggle reuse
---

### Skill for Transition Rules of Glyphs g1, g2, and g3 with Cell Toggle Reuse

#### **g1 (g1)**
- **Rule:** Clicking a g1 cell toggles itself using the shared cell toggle operation.  
  - **Evidence:** Clicking button **I** (g1, initially 0) toggles it to 1.  
  - **Application:** If a g1 cell is 0, clicking it changes it to 1; if it is 1, clicking it changes it to 0. No other cells are affected.  
  - **Unresolved:** No evidence for interactions with neighboring cells for g1.  

#### **g2 (g2)**
- **Rule:** Clicking a g2 cell toggles itself using the shared cell toggle operation.  
  - **Evidence:** Clicking button **E** (g2, initially 0) toggles it to 1.  
  - **Application:** Similar to g1, clicking a g2 cell flips its state (0 ↔ 1) without affecting neighbors.  
  - **Unresolved:** No evidence for interactions with neighboring cells for g2.  

#### **g3 (g3)**
- **Rule:** Clicking a g3 cell toggles itself and one adjacent cell, depending on its pre-click state:  
  - **If 0:** Toggles itself and the cell **below** (e.g., clicking **C** toggles **C** and **D**).  
  - **If 1:** Toggles itself and the cell **left** (e.g., clicking **C** toggles **C** and **B**).  
  - **Evidence:**  
    - Clicking **C** (g3, 0) toggles **C** (1) and **D** (0).  
    - Clicking **C** (g3, 1) toggles **C** (0) and **B** (0).  
  - **Unresolved:** The rule for g3 assumes adjacency based on position, but the exact pattern for other cells (e.g., **D**, **F**) is not tested.  

---

### Application Procedure
1. **For g1/g2:**  
   [reuse skill: cell-toggle-rule | when: clicking g1/g2 cell | provides: toggle cell value]  
   - Toggle the cell itself (0 ↔ 1) using the shared operation.  
2. **For g3:**  
   - If the clicked cell is **0**, toggle itself and the cell **below**.  
   - If the clicked cell is **1**, toggle itself and the cell **left**.  
   - Clip at board boundaries (e.g., no cell below **G** or left of **A**).  

### Unresolved Cases
- **g1/g2:** No evidence for neighbor interactions; rules are based solely on self-toggling.  
- **g3:** Rules are inferred from two examples; further testing is required to confirm generalization.  

This skill applies to the given instance and aligns with the observed transitions.
