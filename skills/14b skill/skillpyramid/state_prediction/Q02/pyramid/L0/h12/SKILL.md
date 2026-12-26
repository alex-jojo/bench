---
name: state-prediction-q02-h12
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Supported Rules:**  
- **K1 (B):**  
  - *BOTH_LEFT:* Swap positions 2 ↔ 5.  
    *(Observed in step 5: B cards at positions 1 and 3.)*  
  - *SPLIT:* Swap positions 1 ↔ 4 and 2 ↔ 3.  
    *(Observed in step 2: B cards at positions 3 and 5.)*  
  - *BOTH_RIGHT:* Swap positions 3 ↔ 4 and 5 ↔ 6.  
    *(Observed in step 3: B cards at positions 4 and 5.)*  

- **K2 (G):**  
  - *SPLIT:* Swap positions 3 ↔ 6.  
    *(Observed in step 1: G cards at positions 1 and 4.)*  
  - *BOTH_RIGHT:* Swap positions 1 ↔ 5 and 2 ↔ 3.  
    *(Observed in step 6: G cards at positions 4 and 5.)*  

- **K3 (R):**  
  - *BOTH_RIGHT:* Swap positions 1 ↔ 4.  
    *(Observed in step 4: R cards at positions 5 and 6.)*  
  - *SPLIT:* Swap positions 4 ↔ 6.  
    *(Observed in step 7: R cards at positions 3 and 6.)*  

**Applicability:**  
- These rules apply to the observed branches in the trajectory (H12).  
- **Unresolved Cases:**  
  - *K2 (G) with BOTH_LEFT:* Not tested in this trajectory.  
  - *K3 (R) with BOTH_LEFT:* Not tested in this trajectory.  

**Evidence:**  
- All tested transitions in H12 align with the above rules.  
- Failed episodes (if any) would provide further constraints, but this trajectory successfully reached the goal.  

**Action Plan:**  
For future tasks, use the above rules to predict queue rearrangements based on the current state and chosen key. Unresolved branches (e.g., K2 with BOTH_LEFT) should be tested separately.  

---  
*Trajectory ID: H12*  
*Observations: Confirmed rules for K1, K2, K3 in observed branches.*  
*Unresolved: K2 (BOTH_LEFT), K3 (BOTH_LEFT) remain untested.*
