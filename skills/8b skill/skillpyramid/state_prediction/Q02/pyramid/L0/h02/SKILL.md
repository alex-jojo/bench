---
name: state-prediction-q02-h02
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q02
---

### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q02

#### **Supported Rules**
1. **Key K2 (Green, G)**  
   - **BOTH_LEFT**: Move the second G card to the end of the queue.  
     - *Example*: Initial positions [1, 2] → [1, 6] (Step 1).  
   - **BOTH_RIGHT**: Move the second G card to position 3.  
     - *Example*: Initial positions [2, 6] → [2, 3] (Step 4).  
   - **SPLIT**: Unresolved (not observed in trajectory).  

2. **Key K1 (Blue, B)**  
   - **BOTH_LEFT**: Move the first B card to position 5 (start of second half).  
     - *Example*: Initial positions [2, 3] → [5, 3] (Step 2).  
   - **BOTH_RIGHT**: Move the first B card to position 3, and the second B card to position 6.  
     - *Example*: Initial positions [4, 5] → [3, 6] (Step 5).  
   - **SPLIT**: Move the first B card to position 4 (second half).  
     - *Example*: Initial positions [3, 5] → [4, 5] (Step 3).  

3. **Key K3 (Red, R)**  
   - **SPLIT**: No change to the queue.  
     - *Example*: Initial positions [1, 4] → unchanged (Step 6).  

#### **Unresolved Cases**
- **K2 (SPLIT)**: No observed examples.  
- **K1 (BOTH_LEFT)**: Only one example (Step 2).  
- **K1 (SPLIT)**: Only one example (Step 3).  

#### **Observations**
- The rules are derived from the trajectory **H02**, where the goal was achieved within the budget.  
- Pressing a key that leaves the queue unchanged (e.g., K3 in Step 6) still consumes an action.  
- The terminal state matches the goal, confirming the rules' validity for observed cases.  

#### **Caveats**
- Untested cases (e.g., K2's SPLIT) may require further validation.  
- The rules assume consistent behavior for the same key and case.  

This skill provides actionable rules for future tasks in the same instance, prioritizing observed patterns while acknowledging limitations.
