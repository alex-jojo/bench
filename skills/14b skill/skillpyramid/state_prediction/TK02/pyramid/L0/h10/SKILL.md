---
name: state-prediction-tk02-h10
description: |
  Skill: Observed Valve Effects from Trajectory H10
---

### Skill: Observed Valve Effects from Trajectory H10

**Supported Rules:**
- **V2 (B-C) in HIGH (B > C):**  
  - A decreases by 1.  
  - B, C, D remain unchanged.  
  *(Observed in step 1: [8,6,4,9] → [7,6,4,9])*  

- **V3 (C-D) in LOW (C < D):**  
  - A decreases by 1.  
  - C decreases by 1.  
  - B, D remain unchanged.  
  *(Observed in steps 2 and 4: [7,6,4,9] → [6,6,3,9] and [7,6,3,8] → [6,6,2,8])*  

- **V1 (A-B) in EQUAL (A = B):**  
  - A increases by 1.  
  - D decreases by 1.  
  - B, C remain unchanged.  
  *(Observed in step 3: [6,6,3,9] → [7,6,3,8])*  

**Applicability:**  
These rules apply to the specific comparison cases and valves observed in trajectory H10.  

**Unresolved Cases:**  
- Effects of V1 in HIGH (A > B) or LOW (A < B).  
- Effects of V2 in EQUAL (B = C) or LOW (B < C).  
- Effects of V3 in HIGH (C > D) or EQUAL (C = D).  

**Evidence:**  
- Trajectory H10 confirms the above rules for the tested conditions.  
- Other possibilities (e.g., different changes for untested comparison cases) remain unverified and require further data.
