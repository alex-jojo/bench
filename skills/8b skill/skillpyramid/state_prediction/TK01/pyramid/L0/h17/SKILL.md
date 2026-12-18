---
name: state-prediction-tk01-h17
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases  
**Supported Rules:**  
- **V2 (B < C):** Delta vector `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1).  
- **V1 (A > B):** Delta vector `[+1, 0, +1, 0]` (A increases by 1, C increases by 1).  

**Applicability:**  
- These rules are derived from trajectory **H17** (steps 1 and 2).  
- **V2's LOW case** (B < C) and **V1's HIGH case** (A > B) are explicitly validated.  
- Other comparison cases (EQUAL, HIGH for V1, etc.) remain **untested** and require further evidence.  

**Unresolved Cases:**  
- **V1's EQUAL or LOW cases** (A = B or A < B) and **V2's EQUAL or HIGH cases** (B = C or B > C) are not covered by the provided data.  
- The effect of **V3** (C and D) is entirely untested.  

**Observations:**  
- The trajectory shows that opening a valve affects **all four tanks** simultaneously, not just the connected ones. For example, V2's LOW case reduces D, and V1's HIGH case increases C.  
- The **budget exhaustion** (reward 0) indicates the goal [10,2,11,3] was not achieved, but this does not invalidate the delta rules.  

**Example:**  
For **V2** with **LOW** (B < C):  
- Before: `[6, 3, 6, 4]` → After: `[6, 2, 7, 3]` (delta: `[0, -1, +1, -1]`).  
For **V1** with **HIGH** (A > B):  
- Before: `[6, 2, 7, 3]` → After: `[7, 2, 8, 3]` (delta: `[+1, 0, +1, 0]`).  

**Note:** This skill applies only to the rules explicitly validated by the given trajectory. Other scenarios may require additional data.
