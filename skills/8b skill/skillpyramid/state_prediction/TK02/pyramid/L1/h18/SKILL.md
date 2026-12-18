---
name: state-prediction-tk02-h18
description: |
  Skill: Valve Delta Rules and Observations with Reuse
---

### Skill: Valve Delta Rules and Observations

**Supported Rules**  
1. **Valve V1**  
   - **HIGH** (A > B): `[ -1, 0, -1, +1 ]`  
     *Observed in step 1 (before: [4,3,2,7] → after: [3,3,1,8])*  
   - **EQUAL** (A = B): `[ +1, 0, 0, -1 ]`  
     *Observed in step 2 (before: [3,3,1,8] → after: [4,3,1,7])*  
   - **LOW** (A < B):  
     ```text
     [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: delta vector]
     ```  
     *Observed in step 5 (before: [2,3,0,7] → after: [3,3,0,7])*  

2. **Valve V2**  
   - **HIGH** (B > C): `[ -1, 0, 0, 0 ]`  
     *Observed in step 4 (before: [3,3,0,7] → after: [2,3,0,7])*  
   - **LOW** (B < C):  
     ```text
     [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: delta vector]
     ```  
     *Observed in step 3 (before: [4,3,1,7] → after: [3,3,0,7])*  

3. **Valve V3**  
   - **LOW** (C < D):  
     ```text
     [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: delta vector]
     ```  
     *Observed in step 3 (before: [4,3,1,7] → after: [3,3,0,7])*  
     *Conflict detected: inconsistent deltas for the same comparison case. No definitive rule established.*  

---

**Observations**  
- **Confirmed Rules**: V1 and V2 deltas are consistent across their observed cases.  
- **Unresolved Case**: V3’s **LOW** comparison case has conflicting deltas, suggesting either an error in the data or an untested rule.  
- **Trajectory Outcome**: The episode ended with a reward of 0 (budget exhausted), indicating the sequence of actions failed to reach the goal. This does not invalidate the derived rules but highlights the need for further testing.  

**Untested Possibilities**  
- V3’s **LOW** case may depend on additional factors (e.g., tank D’s value).  
- Other comparison cases for V2 or V3 may exist but are not observed in this trajectory.  

**Applicability**  
- Rules for V1 and V2 are fully applicable to their respective comparison cases.  
- V3’s **LOW** case remains unresolved and requires further evidence.
