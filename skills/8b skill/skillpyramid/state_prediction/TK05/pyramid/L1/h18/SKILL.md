---
name: state-prediction-tk05-h18
description: |
  Skill: Valve Rule Extraction for Tank Level Changes with Reused Delta Logic
---

## Skill: Valve Rule Extraction for Tank Level Changes with Reused Delta Logic

### Supported Rules
- **V1 (A & B)**:
  - **HIGH (A > B)**: [reuse skill: valve-delta-rule-comparison-cases | when: V1 HIGH | provides: [-1, +1, 0, +1]]
  - **EQUAL (A == B)**: [reuse skill: valve-delta-rule-comparison-cases | when: V1 EQUAL | provides: [-1, 0, 0, 0]]
  - **LOW (A < B)**: [reuse skill: valve-delta-rule-comparison-cases | when: V1 LOW | provides: [-1, 0, +1, 0]]
- **V2 (B & C)**:
  - **HIGH (B > C)**: [reuse skill: valve-delta-rule-comparison-cases | when: V2 HIGH | provides: [0, 0, +1, 0]]
  - **EQUAL (B == C)**: [reuse skill: valve-delta-rule-comparison-cases | when: V2 EQUAL | provides: [-1, 0, +1, -1]]
  - **LOW (B < C)**: [reuse skill: valve-delta-rule-comparison-cases | when: V2 LOW | provides: [+1, 0, +1, 0]]
- **V3 (C & D)**:
  - **HIGH (C > D)**: [reuse skill: valve-delta-rule-comparison-cases | when: V3 HIGH | provides: [0, -1, 0, -1]]
  - **EQUAL (C == D)**: [reuse skill: valve-delta-rule-comparison-cases | when: V3 EQUAL | provides: [0, 0, 0, +1]]
  - **LOW (C < D)**: [reuse skill: valve-delta-rule-comparison-cases | when: V3 LOW | provides: [0, -1, +1, +1]]

### Applicability
- **V1**: Applied in trajectory H18 (steps 5-6), where A > B (HIGH) led to A↓1, B↑1, and C↑1.
- **V2**: Applied in trajectory H18 (steps 1-2), where B > C (HIGH) led to C↑1.
- **V3**: Applied in trajectory H18 (steps 3-4), where C > D (HIGH) led to B↓1, D↓1 (conflict with valve assignment, but consistent with observed deltas).

### Unresolved Cases
- **V3 in HIGH case**: The delta affects B (not part of V3's assigned tanks), suggesting a potential inconsistency in the problem setup or untested rule. Further evidence is needed to validate this rule.

### Evidence from Trajectory H18
- **V1 in HIGH**: Confirmed via steps 5-6.
- **V2 in HIGH**: Confirmed via steps 1-2.
- **V3 in HIGH**: Observed in steps 3-4, but conflicts with valve assignment. This remains an untested possibility unless additional data confirms the rule.
