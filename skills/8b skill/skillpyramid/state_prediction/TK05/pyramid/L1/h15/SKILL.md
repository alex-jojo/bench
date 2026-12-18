---
name: state-prediction-tk05-h15
description: |
  Skill: Valve Delta Rules with Reused Comparison Logic
---

### Skill: Valve Delta Rules with Reused Comparison Logic

**Supported Rules:**
1. **V1 (A-B):**
   - **HIGH (A > B):** [reuse skill: valve-delta-rule-comparison-cases | when: V1 HIGH | provides: delta vector]
   - **LOW (A < B):** [reuse skill: valve-delta-rule-comparison-cases | when: V1 LOW | provides: delta vector]
   - **EQUAL (A = B):** [reuse skill: valve-delta-rule-comparison-cases | when: V1 EQUAL | provides: delta vector]

2. **V2 (B-C):**
   - **HIGH (B > C):** [reuse skill: valve-delta-rule-comparison-cases | when: V2 HIGH | provides: delta vector]
   - **LOW (B < C):** [reuse skill: valve-delta-rule-comparison-cases | when: V2 LOW | provides: delta vector]
   - **EQUAL (B = C):** [reuse skill: valve-delta-rule-comparison-cases | when: V2 EQUAL | provides: delta vector]

3. **V3 (C-D):**
   - **HIGH (C > D):** [reuse skill: valve-delta-rule-comparison-cases | when: V3 HIGH | provides: delta vector]
   - **LOW (C < D):** [reuse skill: valve-delta-rule-comparison-cases | when: V3 LOW | provides: delta vector]
   - **EQUAL (C = D):** [reuse skill: valve-delta-rule-comparison-cases | when: V3 EQUAL | provides: delta vector]

**Notes:**  
- All changes are applied simultaneously to all four tanks, and levels are clamped to ≥0.  
- The rules now delegate to the canonical `valve-delta-rule-comparison-cases` skill for consistency and completeness.  
- The trajectory's reward status (0) remains unaffected by this reuse.
