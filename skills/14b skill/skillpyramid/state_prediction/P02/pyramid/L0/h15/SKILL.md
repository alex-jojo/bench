---
name: state-prediction-p02-h15
description: |
  Skill for Instance P02
---

### Skill for Instance P02

#### Glyph g1
- **Rule**: Clicking a g1 cell always flips the clicked cell, regardless of its original value (0 or 1).  
- **Evidence**:  
  - **Step 3**: Clicked F (g1, value 0) → F flips to 1.  
  - **Step 8**: Clicked F (g1, value 1) → F flips to 0.  
- **Application**: When a g1 cell is clicked, its value is toggled (0 ↔ 1), and no neighbors are affected.  

#### Glyph g2
- **Rule**: Clicking a g2 cell flips the clicked cell if its original value is 0. If the original value is 1, the effect is **not observed** in the provided trajectory.  
- **Evidence**:  
  - **Step 5**: Clicked D (g2, value 0) → D flips to 1. No other changes.  
- **Uncertainty**: No data exists for g2 when clicked on a 1. The rule for g2 when clicked on 1 remains undetermined.  

#### Glyph g3
- **Rule**: Clicking a g3 cell flips the clicked cell if its original value is 0. If the original value is 1, it flips the clicked cell **and the right neighbor** (if it exists).  
- **Evidence**:  
  - **Step 1**: Clicked B (g3, value 0) → B flips to 1.  
  - **Step 2**: Clicked I (g3, value 1) → I flips to 0 (no right neighbor, so only the cell is flipped).  
  - **Step 4**: Clicked B (g3, value 1) → B flips to 0 and right neighbor C flips to 1.  
  - **Step 7**: Clicked I (g3, value 0) → I flips to 1.  
- **Conflict**: **Step 6** (clicking G, g3, value 1) flips G (remains 1) and F (2,3) from 1 to 0. F is not a direct neighbor of G, which contradicts the "right neighbor" rule. This suggests the rule may depend on position or an unobserved pattern.  
- **Application**: When a g3 cell is clicked:  
  - If the clicked cell is **0**, flip only the cell.  
  - If the clicked cell is **1**, flip the cell and the **right neighbor** (if it exists). **Note**: Step 6's result may indicate an untested edge case or position-dependent behavior.  

---

### Summary of Uncertainties
- **g2**: No evidence for clicking a 1.  
- **g3**: Step 6's effect on F (non-adjacent) suggests potential position-dependent rules or unobserved patterns.  

This skill applies to the given instance and may require refinement with additional data.
