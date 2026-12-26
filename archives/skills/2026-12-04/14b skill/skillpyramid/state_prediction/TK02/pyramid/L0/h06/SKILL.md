---
name: state-prediction-tk02-h06
description: |
  Skill: Valve Action Effects Based on Comparison States
---

### Skill: Valve Action Effects Based on Comparison States

**Supported Rules:**  
- **V1 (A-B):** When A is **LOW** compared to B (A < B), opening V1 increases A by 1.  
  - *Evidence:* Trajectory H06, Step 3: A=8 → 9 (LOW before opening).  
- **V2 (B-C):** When B is **LOW** compared to C (B < C), opening V2 decreases A by 1, increases B by 1, and increases D by 1.  
  - *Evidence:* Trajectory H06, Steps 1 and 4: Consistent changes in A, B, D under LOW comparison.  
- **V3 (C-D):** When C is **HIGH** compared to D (C > D), opening V3 increases C by 1.  
  - *Evidence:* Trajectory H06, Steps 2 and 5: C increases by 1 under HIGH comparison.  

**Unresolved Cases:**  
- No evidence for V1 in HIGH/EQUAL, V2 in HIGH/EQUAL, or V3 in LOW/EQUAL.  
- No data on simultaneous valve interactions or edge cases (e.g., zero levels).  

**Observations:**  
- Trajectory H06 confirms the above rules.  
- Other possibilities (e.g., V2 altering C in LOW case) are ruled out by the data.  

**Note:** These rules apply only to the observed comparison states in this instance.
