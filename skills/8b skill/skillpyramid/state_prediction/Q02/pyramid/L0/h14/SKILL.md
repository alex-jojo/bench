---
name: state-prediction-q02-h14
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **Key K1**:
   - **SPLIT**: When both B cards are in split halves (one in 1-3, one in 4-6), the rearrangement rule is `[4,1,2,3,5,6]`.  
     *Example*: Pressing K1 on `["G58","R63","B52","R79","B99","G43"]` (B at positions 3 and 5) resulted in `["R79","G58","R63","B52","B99","G43"]`.
   - **BOTH_RIGHT**: When both B cards are in the right half (positions 4-6), the rule is `[1,2,4,5,6,3]`.  
     *Example*: Pressing K1 on `["R79","G58","R63","B52","B99","G43"]` (B at positions 4 and 5) resulted in `["R79","G58","B52","B99","G43","R63"]`.

2. **Key K2**:
   - **BOTH_RIGHT**: When both G cards are in the right half (positions 4-6), the rule is `[5,1,2,3,4,6]`.  
     *Example*: Pressing K2 on `["R63","B52","R79","B99","G58","G43"]` (G at positions 5 and 6) resulted in `["G58","R63","B52","R79","B99","G43"]`.
   - **SPLIT**: When G cards are split (one in 1-3, one in 4-6), the rule is `[4,1,2,3,5,6]`.  
     *Example*: Pressing K2 on `["G58","R63","B52","R79","B99","G43"]` (G at positions 1 and 5) resulted in `["R79","G58","R63","B52","B99","G43"]`.  
     *Note*: An inconsistency occurs in trajectory `H14` (step 4), where pressing K2 on `["R79","G58","R63","B99","G43","B52"]` (G at positions 2 and 5) left the queue unchanged. This may indicate an exception or data error.

3. **Key K3**:
   - **BOTH_LEFT**: When both R cards are in the left half (positions 1-3), the rule is `[3,1,2,4,5,6]`.  
     *Example*: Pressing K3 on `["R79","G58","R63","B99","G43","B52"]` (R at positions 1 and 3) resulted in `["R63","R79","G58","B99","G43","B52"]`.

**Unresolved Cases:**
- The fourth step in `H14` (pressing K2 in SPLIT case) resulted in no change to the queue, conflicting with the expected rule `[4,1,2,3,5,6]`. This could be due to a specific position configuration or an error in the recorded data. Further observations are needed to validate the rule's consistency. 

**Applicability:**
- These rules apply to the given instance and trajectory, assuming no additional constraints. The terminal reward (0) indicates the goal state was not achieved within the budget, but individual steps (e.g., K1 in SPLIT) were correctly applied.
