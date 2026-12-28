---
name: state-prediction-p02-h13
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**:  
- **If the clicked cell is 1**:  
  - The clicked cell flips to 0.  
  - The **left and right neighbors** flip (if they exist).  
- **If the clicked cell is 0**:  
  - The clicked cell **remains 0**.  
  - No neighbors are affected.  

**Evidence**:  
- In trajectory H13, clicking H (g1, 0) **does not change** the state (after state matches before state).  
- If H were 1, it would flip to 0 and neighbors would flip, but no such case is observed in the provided steps.  

---

#### **g2**  
**Rule**:  
- **Always**:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected, regardless of the clicked cell’s original value.  

**Evidence**:  
- In trajectory H13:  
  - Clicking E (g2, 0) → flips to 1 (no neighbor changes).  
  - Clicking E (g2, 1) → flips to 0 (no neighbor changes).  

---

#### **g3**  
**Rule**:  
- **If the clicked cell is 1**:  
  - The clicked cell flips to 0.  
  - The **right neighbor** flips (if it exists).  
- **If the clicked cell is 0**:  
  - The clicked cell flips to 1.  
  - The **right neighbor** **does not** flip (if it exists).  

**Evidence**:  
- **First step**: Clicking G (g3, 1) → G flips to 0, H (right neighbor) flips from 0 → 1.  
- **Second step**: Clicking G (g3, 0) → G flips to 1, H (right neighbor) **remains 1** (no flip).  
- **Third step**: Clicking B (g3, 1) → B flips to 0, C (right neighbor) flips from 0 → 1.  

---

### Application Procedure  
1. **For g1**:  
   - If the clicked cell is 1, flip it and its left/right neighbors.  
   - If the clicked cell is 0, leave it unchanged.  

2. **For g2**:  
   - Always flip the clicked cell. No neighbors are affected.  

3. **For g3**:  
   - If the clicked cell is 1, flip it and its right neighbor.  
   - If the clicked cell is 0, flip it and leave its right neighbor unchanged.  

**Unresolved Cases**:  
- The rule for g1 when the clicked cell is 1 is not fully validated by the provided steps. Additional observations would be needed to confirm neighbor behavior.  
- The rule for g3 when the clicked cell is 1 and the right neighbor is 1 is untested in the given trajectory.  

**Terminal Reward**:  
- Matches the goal state (e.g., "111001110") for **1**, otherwise **0**.  

**Note**: Rules apply independently of the goal and are based on observed transitions in the provided trajectory.
