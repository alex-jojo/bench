---
name: state-prediction-tk12-h03
description: |
  **Skill: Valve Effects Based on Tank Comparisons**
---

**Skill: Valve Effects Based on Tank Comparisons**

- **V1 (A-B):** When A > B (HIGH), A decreases by 1, C increases by 1, D decreases by 1. *(Observed in step 3 of H03)*
- **V2 (B-C):** When B > C (HIGH), A increases by 1, B decreases by 1, D decreases by 1. *(Observed in steps 2, 4, 7 of H03)*
- **V3 (C-D):** 
  - When C < D (LOW), A increases by 1, B increases by 1, C decreases by 1. *(Observed in step 1 of H03)*
  - When C > D (HIGH), B increases by 1, C decreases by 1. *(Observed in step 5 of H03)*
- **Unresolved Cases:** EQUAL comparisons for V1, V2, and V3 have not been tested in this trajectory. 

This rule applies to the observed conditions in trajectory H03. Unresolved cases (EQUAL comparisons) remain untested and require further evidence.
