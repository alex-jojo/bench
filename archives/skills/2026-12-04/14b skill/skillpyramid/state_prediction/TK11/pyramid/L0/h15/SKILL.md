---
name: state-prediction-tk11-h15
description: |
  Skill: V1 Low-to-High Adjustment
---

### Skill: V1 Low-to-High Adjustment

**Observations from Trajectory H15:**  
- When **V1** is opened and **A is LOW** compared to B (e.g., step 2: [7,10,6,7] → [8,9,6,8], step 5: [8,9,6,5] → [9,8,6,6]), **A increases by 1** and **B decreases by 1**.  
- This pattern is **confirmed by two distinct steps** in the trajectory, indicating a reliable rule for V1 under the "LOW" comparison.  

**Unresolved Cases:**  
- **V2** and **V3** behavior remains **untested** in this trajectory. For example, in step 1 (V2 opened with B=10, C=6), the observed change (D decreases) contradicts the valve's assignment to B and C, suggesting either data inconsistency or unobserved rules.  
- **V2** could have different effects under "HIGH," "EQUAL," or "LOW" comparisons, but no consistent pattern is evident in the given steps.  

**Applicability:**  
- Apply the **V1 LOW rule** when A < B.  
- Avoid assuming V2/V3 rules until further evidence is available.  

**Citations:**  
- Confirmed by steps 2 and 5 of trajectory H15.  
- Inconsistent V2 behavior in steps 1, 3, 6, and 7.
