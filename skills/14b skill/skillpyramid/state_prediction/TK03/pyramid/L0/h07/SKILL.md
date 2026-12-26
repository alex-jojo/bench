---
name: state-prediction-tk03-h07
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
1. **V1 (A-B):** When A > B (HIGH), opening V1 increases A by 1.  
   - *Evidence:* Trajectory H07 steps 1 and 5 ([9,8,8,2] → [10,8,8,2] and [9,8,6,3] → [10,8,6,3]).

2. **V2 (B-C):**  
   - **EQUAL (B = C):** Decreases A by 1, B and C by 1 each.  
     - *Evidence:* H07 step 2 ([10,8,8,2] → [9,8,7,2]).  
   - **HIGH (B > C):** Increases D by 1.  
     - *Evidence:* H07 steps 3 ([9,8,7,2] → [9,8,7,3]) and 6 ([10,8,6,3] → [10,8,6,4]).

3. **V3 (C-D):** When C > D (HIGH), decreases C by 1.  
   - *Evidence:* H07 step 4 ([9,8,7,3] → [9,8,6,3]).

**Unresolved Cases:**  
- V1 in EQUAL (A = B) or LOW (A < B) cases.  
- V2 in LOW (B < C) case.  
- V3 in EQUAL (C = D) or LOW (C < D) cases.  

**Observations:**  
- The rules above are derived from H07’s steps where the valve action and tank comparisons directly matched the observed level changes.  
- Other scenarios (e.g., V2 in LOW) remain untested and cannot be ruled out based on this trajectory.  

**Application:**  
Use these rules to predict tank changes when the specified valve opens, ensuring all updates are applied simultaneously and clamped at zero if negative.
