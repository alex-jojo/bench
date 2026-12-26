---
name: state-prediction-tk07-h14
description: |
  Skill: Valve Adjustment Rules Based on Tank Comparisons with Anomaly Handling
---

### Skill: Valve Adjustment Rules Based on Tank Comparisons with Anomaly Handling

**Rules:**  
- **Valve V1 (A and B):**  
  - If **A < B**: A increases by 1, B decreases by 1.  
  - If **A == B**: No change.  
  - If **A > B**: A decreases by 1, B increases by 1.  

- **Valve V2 (B and C):**  
  - If **B < C**: B increases by 1, C decreases by 1.  
  - If **B == C**: No change.  
  - If **B > C**: B decreases by 1, C increases by 1.  

- **Valve V3 (C and D):**  
  - If **C < D**: C increases by 1, D decreases by 1.  
  - If **C == D**: No change.  
  - If **C > D**: C decreases by 1, D increases by 1.  

**Applicability:**  
These rules apply **only to the connected tanks** of the opened valve. Other tanks remain unchanged. If a resulting level is below zero, it is set to zero.  

**Unresolved Cases:**  
- **Observation in Trajectory H14:**  
  - In steps involving **V2** (e.g., step 2), the **D tank** increased by 1 despite the valve affecting only B and C. This contradicts the expected rule, suggesting **untested possibilities** (e.g., unintended side effects or data inconsistencies).  
  - Similarly, in steps involving **V3** (e.g., step 3), the **B tank** decreased by 1, which is not part of the connected tanks. This could indicate **data errors** or **unaccounted interactions**.  

**Conclusion:**  
The rules are **supported by most steps** (e.g., V2 in steps 1, 5, 6; V3 in steps 3, 4, 7). However, **anomalies** like unexpected changes in non-connected tanks (e.g., D in step 2, B in step 3) **rule out** the possibility of a universal rule for all scenarios. These anomalies may stem from **data inaccuracies** or **unobserved edge cases** (e.g., tank levels reaching zero).  

**Citation:**  
Trajectory H14 demonstrates consistent adjustments for V2 and V3 when connected tanks are compared, but **untested possibilities** remain for non-connected tank changes.

[reuse skill: valve-adjustment-based-on-comparison | when: valve comparison rules | provides: standardized tank adjustments]
