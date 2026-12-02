---
name: state-prediction-tk03-h06
description: |
  Skill: Valve Effects Based on Tank Comparisons with Reuse of Deterministic Adjustments
---

### Skill: Valve Effects Based on Tank Comparisons

**Rules:**
- **V1 (A and B):**  
  - **HIGH (A > B):** [reuse skill: valve-comparison-adjustment | when: V1 HIGH | provides: A+1, B]  

- **V2 (B and C):**  
  - **LOW (B < C):** [reuse skill: valve-comparison-adjustment | when: V2 LOW | provides: B-1, C+1]  

- **V3 (C and D):**  
  - **LOW (C < D):** [reuse skill: valve-comparison-adjustment | when: V3 LOW | provides: C+1, D]  
  - **EQUAL (C = D):** [reuse skill: valve-comparison-adjustment | when: V3 EQUAL | provides: C-1, D]  

**Observations:**  
- **Trajectory H06** confirms the effects for V2 (LOW) and V3 (LOW/EQUAL). For V1, only the HIGH case is observed.  
- **Unresolved cases:**  
  - For V1, the effect when A < B (LOW) or equal is untested.  
  - For V2, the effect when B > C (HIGH) is untested.  
  - For V3, the effect when C > D (HIGH) is untested.  

**Conclusion:**  
The observed effects are consistent with specific comparisons, but other cases remain untested. This skill delegates deterministic adjustments to the shared `valve-comparison-adjustment` skill for resolved comparisons, while retaining context-specific rules for observed scenarios.
