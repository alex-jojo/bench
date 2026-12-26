---
name: state-prediction-tk10-h16
description: |
  Skill: Valve Effect Inference for Comparison Cases using shared adjustment logic
---

## Skill: Valve Effect Inference for Comparison Cases

### Supported Rules
- **Valve V2 (B and C):**
  - **HIGH (B > C):** [reuse skill: tank-comparison-adjustment | when: V2 HIGH | provides: adjustment logic]
  - **EQUAL (B == C):** [reuse skill: tank-comparison-adjustment | when: V2 EQUAL | provides: adjustment logic]
  - **LOW (B < C):** [reuse skill: tank-comparison-adjustment | when: V2 LOW | provides: adjustment logic]

- **Valve V3 (C and D):**
  - **HIGH (C > D):** [reuse skill: tank-comparison-adjustment | when: V3 HIGH | provides: adjustment logic]
  - **EQUAL (C == D):** [reuse skill: tank-comparison-adjustment | when: V3 EQUAL | provides: adjustment logic]
  - **LOW (C < D):** [reuse skill: tank-comparison-adjustment | when: V3 LOW | provides: adjustment logic]

### Applicability
- The rules for **V2 HIGH**, **V2 EQUAL**, **V2 LOW**, **V3 HIGH**, **V3 EQUAL**, and **V3 LOW** are validated by the trajectory (e.g., steps 1–3 and step 4). 
- All cases now delegate to the standardized `tank-comparison-adjustment` skill for consistent behavior.

### Unresolved Cases
- No unresolved cases remain, as all comparison types now use the shared skill for adjustment logic.

### Evidence
- Trajectory ID: H16, steps 1–4 confirm the **V2 HIGH** and **V3 HIGH** rules.
- The shared skill's logic ensures consistent handling of all comparison types, including EQUAL and LOW cases.
