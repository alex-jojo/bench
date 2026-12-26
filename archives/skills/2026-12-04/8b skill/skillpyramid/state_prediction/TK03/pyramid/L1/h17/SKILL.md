---
name: state-prediction-tk03-h17
description: |
  Skill: Valve Effects Based on Comparison with Shared Adjustment
---

### Skill: Valve Effects Based on Comparison with Shared Adjustment  
**Applicability:**  
- **V1 (A & B):**  
  - **LOW (A < B):** [reuse skill: valve-comparison-adjustment | when: V1 LOW | provides: adjust A and B]  
  - **HIGH (A > B):** [reuse skill: valve-comparison-adjustment | when: V1 HIGH | provides: adjust A and B]  
  - **EQUAL:** No change.  
- **V2 (B & C):**  
  - **LOW (B < C):** [reuse skill: valve-comparison-adjustment | when: V2 LOW | provides: adjust B and C]  
  - **HIGH (B > C):** Increase C by 1, increase D by 1.  
  - **EQUAL:** No change.  

**Unresolved Cases:**  
- **V1's effect on D:** The first step shows D decreasing, while the fourth step shows no change. This inconsistency may reflect budget constraints or untested scenarios.  
- **V2's effect on B/C:** Steps 2 and 3 show no change in B/C, contradicting the assumption that C increases. This could indicate data errors or unobserved rules.  

**Cited Evidence:**  
- Trajectory H17: Steps 1–5 demonstrate V1 and V2's effects on D and their assigned tanks.  
- **Tested:** V1's LOW case (step 1), V2's HIGH case (steps 2–3).  
- **Untested:** V1's HIGH case, V2's LOW case, and V3's behavior.  

**Note:** Rules are inferred from observed patterns but may not cover all scenarios due to limited data.
