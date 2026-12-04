---
name: state-prediction-tk12-h10
description: |
  Provisional Skill for Valve Actions
---

### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H10:**

1. **V1 (A-B Pair):**  
   - **When A > B (HIGH):**  
     - A decreases by 1, B stays the same, C increases by 1, D decreases by 1.  
     *(Observed in step 1: [8,4,2,10] → [7,4,3,9])*  

2. **V2 (B-C Pair):**  
   - **When B > C (HIGH):**  
     - A increases by 1, B decreases by 1, C stays the same, D decreases by 1.  
     *(Observed in step 3: [8,5,2,9] → [9,4,2,8])*  

3. **V3 (C-D Pair):**  
   - **When C < D (LOW):**  
     - A increases by 1, B increases by 1, C decreases by 1, D stays the same.  
     *(Observed in steps 2 and 4: [7,4,3,9] → [8,5,2,9] and [9,4,2,8] → [10,5,1,8])*  

**Applicability & Unresolved Cases:**  
- These rules apply to the observed comparison states (HIGH for V1/V2, LOW for V3) in the trajectory.  
- **Untested possibilities** include:  
  - V1 behavior when A = B (EQUAL) or A < B (LOW).  
  - V2 behavior when B = C (EQUAL) or B < C (LOW).  
  - V3 behavior when C = D (EQUAL) or C > D (HIGH).  
- **No evidence** rules out alternative changes for untested cases.  

**Example:**  
If V1 is opened and A = B, the system might adjust levels differently (e.g., no change or a different distribution), but this remains unconfirmed.  

**Trajectory Evidence:**  
- Confirmed via steps in H10 (ID: H10) with before/after comparisons.  
- Reward = 1 indicates goal achievement via these observed rules.
