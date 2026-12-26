---
name: state-prediction-tk05-h18
description: |
  Skill: Valve Action Rules from Observed Trajectory H18
---

### Skill: Valve Action Rules from Observed Trajectory H18

**Observed Rules:**
- **V1 (A-B):** When A > B (HIGH), delta = [-1, +1, 0, 0].  
  *Evidence:* Steps 5 and 6 of H18 show A decreases by 1 and B increases by 1 when V1 is opened under HIGH (A > B).  
- **V2 (B-C):** When B > C (HIGH), delta = [0, 0, +1, 0].  
  *Evidence:* Steps 1 and 2 of H18 show C increases by 1 when V2 is opened under HIGH (B > C).  
- **V3 (C-D):** When C > D (HIGH), delta = [0, -1, 0, -1].  
  *Evidence:* Steps 3 and 4 of H18 show B decreases by 1 and D decreases by 1 when V3 is opened under HIGH (C > D).  

**Applicability:**  
These rules apply **only when the comparison case is HIGH** (left tank > right tank) for the valve’s assigned pair. The observed trajectory confirms these deltas under HIGH conditions but does not test EQUAL or LOW cases for any valve.  

**Unresolved Cases:**  
- No evidence exists for V1, V2, or V3 when the comparison is EQUAL (A=B, B=C, or C=D) or LOW (A < B, B < C, or C < D).  
- The trajectory does not confirm whether these deltas are unique to HIGH or vary across cases.  

**Note:** The observed rules are supported by H18’s steps but require further testing to generalize beyond HIGH scenarios.
