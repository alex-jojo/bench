---
name: state-prediction-q06-h05
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q06
---

### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q06

#### **Supported Rules**
1. **Key K3 (Color R)**  
   - **SPLIT Case**:  
     - Move the **left R** card to the **next position in the first half** (positions 1–3).  
     - Move the **right R** card to **position 6**.  
     *Example*: In step 2 (before: positions 2 and 5), after pressing K3, R moves to positions 3 and 6.  
   - **BOTH_RIGHT Case**:  
     - Move the **left R** card to **position 5**.  
     *Example*: In step 5 (before: positions 4 and 6), after pressing K3, R moves to positions 5 and 6.  

2. **Key K1 (Color G)**  
   - **BOTH_LEFT Case**:  
     - Move the **right G** card to **position 6**.  
     *Example*: In step 3 (before: positions 1 and 2), after pressing K1, G moves to positions 1 and 6.  

3. **Key K2 (Color B)**  
   - **BOTH_LEFT Case**:  
     - Move the **left B** card to **position 2**.  
     - Move the **right B** card to **position 4**.  
     *Example*: In step 1 (before: positions 1 and 3), after pressing K2, B moves to positions 2 and 4.  

#### **Unresolved Cases**  
- **K3 in BOTH_LEFT**: Not tested in the trajectory.  
- **K3 in SPLIT with different positions**: Not tested (e.g., positions 1 and 4).  
- **K1 in SPLIT or BOTH_RIGHT**: Not tested.  
- **K2 in SPLIT or BOTH_RIGHT**: Not tested.  

#### **Observations**  
- The rules are derived from the steps in trajectory H05, where the terminal reward was **0**, indicating the goal was not achieved within the budget.  
- The rules apply only to the specific cases observed; other scenarios remain untested.  

#### **Caveats**  
- A single example (e.g., K1 in BOTH_LEFT) does not confirm an "always" rule.  
- The rules may not generalize to all possible queue configurations.  

This skill is based on the provided trajectory and does not assume additional untested cases.
