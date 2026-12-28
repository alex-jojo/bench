---
name: state-prediction-p08-h06
description: |
  Skill Output
---

### Skill Output

#### Supported Rules

**g1**  
- **Rule**: [reuse skill: cell-flip-atomic | when: clicking g1 | provides: flip cell without neighbors]  
- **Supporting Evidence**:  
  - Clicking `B` (g1, 1) in the trajectory flips it to 0 (step 2).  
  - Clicking `E` (g1, 1) in the trajectory flips it to 0 (step 3).  
  - Clicking `I` (g1, 1) in the trajectory flips it to 0 (step 2).  

**g2**  
- **Rule**: [reuse skill: cell-flip-atomic | when: clicking g2 | provides: flip cell without neighbors]  
- **Supporting Evidence**:  
  - Clicking `G` (g2, 0) in the trajectory flips it to 1 (step 1).  
  - Clicking `G` (g2, 1) in the trajectory flips it to 0 (step 5).  

**g3**  
- **Rule**: Clicking a cell with glyph `g3` flips the cell and its **right neighbor**.  
- **Supporting Evidence**:  
  - Clicking `A` (g3, 1) in the trajectory flips it to 0 and flips the right neighbor `B` (from 1 to 0) (step 4).  

#### Unresolved Cases  
- The rule for `g3` does not explicitly account for the **down neighbor** (e.g., cell `F` in the initial state is g3, but no evidence exists for its interaction with the down neighbor `I`).  
- No data exists to confirm whether `g3` interacts with the down neighbor in other configurations.  

#### Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** before the click:  
   - For `g1` or `g2`: [reuse skill: cell-flip-atomic | when: clicking g1/g2 | provides: flip cell without neighbors]  
   - For `g3`: Flip the cell and its **right neighbor** (if it exists).  
3. **Apply changes simultaneously** using the original board state.  

#### Cited Trajectories  
- **Trajectory H06**: Demonstrates the rules for `g1`, `g2`, and `g3` through observed transitions.  
- **Step 4 (clicking A)**: Confirms the `g3` rule (cell and right neighbor flip).  
- **Steps 1 and 5 (clicking G)**: Confirms the `g2` rule (cell flips only).  
- **Steps 2 and 3 (clicking B/E/I)**: Confirms the `g1` rule (cell flips only).  

This skill is grounded in the observed transitions and adheres to the problem constraints.
