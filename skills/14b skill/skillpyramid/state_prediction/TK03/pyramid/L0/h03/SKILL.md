---
name: state-prediction-tk03-h03
description: |
  Skill: Valve Action Rules from Trajectory H03
---

### Skill: Valve Action Rules from Trajectory H03

**Supported Rules:**  
- **V1 (A-B):** When **A > B** (HIGH), opening V1 increases **A by 1** ([+1, 0, 0, 0]).  
- **V2 (B-C):** When **B < C** (LOW), opening V2 decreases **A and B by 1**, increases **C by 1** ([-1, -1, +1, 0]).  
- **V3 (C-D):** When **C > D** (HIGH), opening V3 decreases **C by 1** ([0, 0, -1, 0]).  

**Applicability:**  
These rules are confirmed by the observed transitions in **trajectory H03**. For example:  
- V1’s HIGH case (A > B) caused A to increase by 1 in steps 3–6.  
- V2’s LOW case (B < C) caused A/B to decrease and C to increase in step 1.  
- V3’s HIGH case (C > D) caused C to decrease in steps 2 and 7.  

**Unresolved Cases:**  
- **V1** when **A < B** (LOW) or **A = B** (EQUAL): No evidence in this trajectory.  
- **V2** when **B > C** (HIGH) or **B = C** (EQUAL): Not tested.  
- **V3** when **C < D** (LOW) or **C = D** (EQUAL): Not tested.  

**Conclusion:**  
These rules apply to the observed comparison cases in H03, but other scenarios remain untested and could yield different outcomes.
