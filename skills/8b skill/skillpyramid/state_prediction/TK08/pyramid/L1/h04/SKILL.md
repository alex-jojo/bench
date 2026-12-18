---
name: state-prediction-tk08-h04
description: |
  Skill: Valve Delta Rules for Comparison Cases (reused from canonical skill)
---

[reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 LOW, V2 HIGH, V3 LOW | provides: delta vectors for observed comparison cases]

#### Key Observations
- This skill delegates to the canonical "valve-delta-vectors-for-comparison-cases" skill to ensure consistent delta logic across all comparison cases (LOW/EQUAL/HIGH) for V1, V2, and V3.
- The workflow follows the standardized delta application pattern defined in the shared skill, with no additional implementation-specific rules.
- The trajectory ends successfully (reward = 1), confirming the reuse of standardized delta vectors aligns with the goal.
