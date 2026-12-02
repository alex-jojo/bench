---
name: state-prediction-tk03-h04
description: |
  Skill: Valve Behavior Based on Tank Comparison with Reused Adjustment Logic
---

### Skill: Valve Behavior Based on Tank Comparison with Reused Adjustment Logic

**Rules:**  
- **Valve V1 (A and B):**  
  - If **A > B (HIGH)**: [reuse skill: valve-comparison-adjustment | when: V1 HIGH | provides: A increase]  
  - If **A < B (LOW)**: [reuse skill: valve-comparison-adjustment | when: V1 LOW | provides: B increase]  
  - If **A == B (EQUAL)**: No change.  

- **Valve V2 (B and C):**  
  - If **B > C (HIGH)**: [reuse skill: valve-comparison-adjustment | when: V2 HIGH | provides: C increase]  
  - If **B < C (LOW)**: [reuse skill: valve-comparison-adjustment | when: V2 LOW | provides: B decrease, C increase]  
  - If **B == C (EQUAL)**: [reuse skill: valve-comparison-adjustment | when: V2 EQUAL | provides: B decrease, C decrease]  

- **Valve V3 (C and D):**  
  - If **C < D (LOW)**: [reuse skill: valve-comparison-adjustment | when: V3 LOW | provides: C increase]  
  - If **C > D (HIGH)**: [reuse skill: valve-comparison-adjustment | when: V3 HIGH | provides: D increase]  
  - If **C == D (EQUAL)**: [reuse skill: valve-comparison-adjustment | when: V3 EQUAL | provides: C decrease]  

**Applicability:**  
These rules use the shared valve-comparison-adjustment skill for deterministic adjustments (HIGH/LOW/EQUAL with observed patterns). Unresolved cases (e.g., V1 EQUAL/LOW, V2 HIGH, V3 HIGH) retain their original handling.  

**Unresolved Cases:**  
- **Step 7** (V2 opened on [11,9,7,7] → [11,9,7,8]):  
  The shared skill predicts **C** should increase from 7 to 8, but **D** also increases. This inconsistency suggests either a trajectory error or an untested edge case (e.g., simultaneous effects on non-assigned tanks).  
- **Step 8** (V2 opened on [11,9,7,8] → [11,9,7,9]):  
  Again, **D** increases, which violates the rule that **V2** only affects **B** and **C**.  

**Conclusion:**  
The shared skill handles most resolved cases, but edge cases require further validation. Future tasks should verify consistency with additional data.
