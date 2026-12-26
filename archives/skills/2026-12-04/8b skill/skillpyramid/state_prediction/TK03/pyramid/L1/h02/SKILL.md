---
name: state-prediction-tk03-h02
description: |
  Skill: Valve Effects Based on Comparison with Reuse of Deterministic Adjustments
---

### Skill: Valve Effects Based on Comparison

**Supported Rules:**

- **V1 (A and B):**  
  - **HIGH (A > B):** [reuse skill: valve-comparison-adjustment | when: V1 HIGH | provides: A increases, B unchanged]  
    *Example:* [4, 2, 5, 4] → [5, 2, 5, 4] (A=4→5, B=2→2).  
  - **EQUAL (A = B):** Unobserved in the trajectory. Possible rule: A increases by 1, B decreases by 1 (assumed pattern from EQUAL case).  
  - **LOW (A < B):** Unobserved in the trajectory. Possible rule: A increases by 1, B decreases by 1 (assumed pattern from EQUAL case).  

- **V2 (B and C):**  
  - **LOW (B < C):** [reuse skill: valve-comparison-adjustment | when: V2 LOW | provides: B decreases, C increases]  
    *Example:* [5, 3, 4, 4] → [4, 2, 5, 4] (B=3→2, C=4→5).  
  - **HIGH (B > C):** Unobserved. Possible rule: B increases by 1, C decreases by 1 (assumed pattern from LOW case).  
  - **EQUAL (B = C):** Unobserved. Possible rule: B increases by 1, C decreases by 1 (assumed pattern).  

- **V3 (C and D):**  
  - **EQUAL (C = D):** [reuse skill: valve-comparison-adjustment | when: V3 EQUAL | provides: C decreases, D unchanged]  
    *Example:* [4, 4, 8, 4] → [4, 4, 7, 4] (C=8→7, D=4→4).  
  - **LOW (C < D):** Unobserved. Possible rule: C increases by 1, D decreases by 1 (assumed pattern).  
  - **HIGH (C > D):** Unobserved. Possible rule: C increases by 1, D decreases by 1 (assumed pattern).  

**Unresolved Cases:**  
- **V1 LOW (A < B):** No observed data. Could involve A increasing and B decreasing (as in EQUAL case) or other patterns.  
- **V2 HIGH (B > C) and EQUAL:** No observed data. Rules are speculative.  
- **V3 LOW and HIGH:** No observed data. Rules are speculative.  

**Applicability:**  
- Rules are validated by the trajectory's observed steps. Other cases remain untested and require further evidence.
