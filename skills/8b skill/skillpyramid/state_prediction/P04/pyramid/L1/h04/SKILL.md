---
name: state-prediction-p04-h04
description: |
  Skill for Instance P04 with flipped cell reuse
---

# Skill for Instance P04

## Glyph Transition Rules

### **g1 Rule**
- **Action:** [reuse skill: flip-cell-value | when: g1 cell clicked | provides: cell flip]  
  Clicking a g1 cell toggles its value.  
- **Evidence:**  
  - Clicking **G** (g1, original value 0) changes it to 1.  
  - Clicking **D** (g1, original value 1) changes it to 0.  
  - Clicking **I** (g1, original value 1) changes it to 0.  
- **Application:** When a g1 cell is clicked, its value is toggled (0 → 1, 1 → 0). No neighbors are affected.

### **g2 Rule**
- **Action:** [reuse skill: flip-cell-value | when: g2 cell clicked | provides: cell flip]  
  Clicking a g2 cell toggles its value and the right neighbor (if it exists).  
- **Evidence:**  
  - Clicking **B** (g2, original value 1) flips itself to 0 and the right neighbor **C** (g3) from 0 to 1.  
  - Clicking **F** (g2, original value 0) flips itself to 1 (no right neighbor, so only itself changes).  
- **Application:** When a g2 cell is clicked, it toggles itself (via flip-cell-value) and, if a right neighbor exists, toggles that neighbor.

### **g3 Rule**
- **Uncertain:** No steps in the trajectory involve clicking a g3 cell, so its transition rule cannot be determined from the given data.  
- **Possibility:** If a g3 cell is clicked, it might follow a rule similar to g1 or g2, but this is untested. For example, it could flip itself or interact with neighbors, but there is no evidence to confirm this.

---

## Application Procedure
1. **For g1 cells:** [reuse skill: flip-cell-value] to toggle the cell itself. Example: Clicking **D** (g1) changes it from 1 to 0.  
2. **For g2 cells:** [reuse skill: flip-cell-value] to toggle the cell, then toggle the right neighbor (if exists). Example: Clicking **B** (g2) toggles **B** and **C**.  
3. **For g3 cells:** Rule is **unconfirmed**. If a g3 cell is clicked, its behavior depends on unobserved rules. No application is possible without additional data.

---

## Notes
- **g1** and **g2** rules now delegate the core "flip cell" operation to `flip-cell-value`.  
- **g3** rule remains unresolved due to lack of direct observations. Future experiments with g3 clicks are needed to confirm its behavior.
