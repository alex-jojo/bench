---
name: state-prediction-q06-h20
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q06
---

### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q06

#### Supported Rules
1. **K1 (G)**  
   - **BOTH_RIGHT**: Swap positions 1 and 3.  
     *Example*: Trajectory H20, Step 3: Before `["B98","B38","R20","G68","R9","G87"]` → After `["R20","B98","B38","G68","R9","G87"]` (positions 1 and 3 swapped).  
   - **Unresolved**: No evidence for `BOTH_LEFT` or `SPLIT` cases.

2. **K2 (B)**  
   - **BOTH_RIGHT**: Move the rightmost B card to position 2, leaving the left B card in its original position.  
     *Example*: Trajectory H20, Step 1: Before `["R9","G87","R20","G68","B98","B38"]` → After `["R9","B38","R20","G68","B98","G87"]` (B38 moved to position 2).  
   - **BOTH_LEFT**: Shift both B cards right by one position (positions 3 and 4).  
     *Example*: Trajectory H20, Step 4: Before `["R20","B98","B38","G68","R9","G87"]` → After `["G68","R20","B98","B38","R9","G87"]` (B98 and B38 shifted to positions 3 and 4).  
   - **Unresolved**: No evidence for `SPLIT` cases.

3. **K3 (R)**  
   - **BOTH_LEFT**: Move the leftmost R card to position 5, leaving the right R card in its original position.  
     *Example*: Trajectory H20, Step 2: Before `["R9","B38","R20","G68","B98","G87"]` → After `["B98","B38","R20","G68","R9","G87"]` (R9 moved to position 5).  
   - **Unresolved**: No evidence for `BOTH_RIGHT` or `SPLIT` cases.

#### Unresolved Cases
- **Split configurations** for all keys lack observed examples.  
- **BOTH_LEFT** for K1 and `BOTH_RIGHT`/`SPLIT` for K3 remain untested.  

#### Notes
- The terminal reward of `0` in trajectory H20 indicates the goal state was not achieved within the budget, but individual steps (e.g., K2's `BOTH_RIGHT` rule) are validated.  
- Rules are derived from observed transitions, but alternative explanations (e.g., different rearrangement logic) are possible for unresolved cases.  

---  
This skill applies to the instance Q06 and is based on trajectory H20. Future steps must test unresolved cases to refine rules.
