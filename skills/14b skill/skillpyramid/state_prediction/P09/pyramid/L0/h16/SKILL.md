---
name: state-prediction-p09-h16
description: |
  Skill for Instance P09
---

# Skill for Instance P09

## Glyph g1 Rules
**Evidence**:  
- **Clicking g1 on 0**:  
  - *Step 2*: Clicking E (g1) on 0 flipped E to 1 and set right (F) and down (H) neighbors to 0 if they were 1.  
  - *Step 8*: Clicking E (g1) on 0 flipped E to 1 and set down (H) neighbor to 0 if it was 1 (right neighbor F was 0, unchanged).  
  - **Rule**: When a g1 cell is 0, flipping it to 1 and setting **right** and **down** neighbors to 0 if they were 1.  

- **Clicking g1 on 1**:  
  - No observations in this trajectory (no g1 cell was 1 and clicked).  

**Application**:  
- For a g1 cell:  
  - If the cell is 0 before the click, flip it to 1 and set right/down neighbors to 0 if they were 1.  
  - If the cell is 1 before the click (untested), apply the inverse rule (flip to 0 and set right/down neighbors to 1 if they were 0).  

---

## Glyph g2 Rules  
**Evidence**:  
- **Clicking g2 on 0**:  
  - *Step 5*: Clicking C (g2) on 0 flipped it to 1.  
- **Clicking g2 on 1**:  
  - *Step 1*: Clicking A (g2) on 1 flipped it to 0.  

**Rule**:  
- g2 cells **always flip** (0→1 or 1→0) when clicked. **No effect on neighbors**.  

**Application**:  
- Clicking any g2 cell toggles its value (0↔1) without affecting adjacent cells.  

---

## Glyph g3 Rules  
**Evidence**:  
- **Clicking g3 on 0**:  
  - *Step 7*: Clicking H (g3) on 0 flipped it to 1.  
- **Clicking g3 on 1**:  
  - *Step 6*: Clicking G (g3) on 1 flipped it to 0.  

**Rule**:  
- g3 cells **always flip** (0→1 or 1→0) when clicked. **No effect on neighbors**.  

**Application**:  
- Clicking any g3 cell toggles its value (0↔1) without affecting adjacent cells.  

---

## Unresolved Cases  
- **g1 on 1**: No observations in this trajectory. Cannot confirm if the rule is symmetric (flip and set neighbors to 1 if they were 0).  
- **Boundary behavior for g1**: The rule assumes right/down neighbors exist; at board edges, only applicable neighbors are affected (e.g., corner cells only affect one neighbor).  

**Note**: The step 4 discrepancy (clicking E on 0 had no visible effect) may indicate an error in the data or unobserved rule conditions. The derived rules are supported by the majority of observations.
