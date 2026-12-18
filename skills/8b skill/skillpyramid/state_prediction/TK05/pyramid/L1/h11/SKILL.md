---
name: state-prediction-tk05-h11
description: |
  Skill: Valve Delta Rules for Observed Cases with Reuse
---

### Skill: Valve Delta Rules for Observed Cases  
**Supported Rules:**  
- **Valve V1 (A & B):**  
  - **HIGH (A > B):** [reuse skill: valve-delta-rule-comparison-cases | when: V1 and HIGH | provides: delta vector]  
  - **LOW (A < B):** [reuse skill: valve-delta-rule-comparison-cases | when: V1 and LOW | provides: delta vector]  
- **Valve V2 (B & C):**  
  - **EQUAL (B = C):** [reuse skill: valve-delta-rule-comparison-cases | when: V2 and EQUAL | provides: delta vector]  
  - **LOW (B < C):** [reuse skill: valve-delta-rule-comparison-cases | when: V2 and LOW | provides: delta vector]  
- **Valve V3 (C & D):**  
  - **EQUAL (C = D):** [reuse skill: valve-delta-rule-comparison-cases | when: V3 and EQUAL | provides: delta vector]  

**Observations:**  
- The trajectory's reward is 0 (goal not met), but individual steps comply with the inferred rules.  
- All deltas are applied simultaneously to all four tanks, with levels clamped to ≥0.  

**Note:** This skill delegates to the standardized delta rules in `valve-delta-rule-comparison-cases` for all cases. Unresolved scenarios in the shared skill require further experimentation.
