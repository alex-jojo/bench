---
name: state-prediction-tk07-h01
description: |
  Skill: Valve Effects Based on Tank Comparisons with Reused Shared Logic
---

### Skill: Valve Effects Based on Tank Comparisons with Reused Shared Logic

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **HIGH (A > B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 HIGH | provides: level adjustments]
   - **EQUAL (A = B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 EQUAL | provides: level adjustments]
   - **LOW (A < B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 LOW | provides: level adjustments]

2. **Valve V2 (B and C):**
   - **EQUAL (B = C):** [reuse skill: valve-adjustment-based-on-comparison | when: V2 EQUAL | provides: level adjustments]
   - **LOW (B < C):** [reuse skill: valve-adjustment-based-on-comparison | when: V2 LOW | provides: level adjustments]

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 HIGH | provides: level adjustments]
   - **EQUAL (C = D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 EQUAL | provides: level adjustments]
   - **LOW (C < D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 LOW | provides: level adjustments]

**Applicability:**
- These rules are derived from the trajectory **H01**, where specific valve openings and resulting level changes are observed. The shared skill handles all comparison scenarios for V1, V2, and V3, ensuring standardized adjustments across all tanks.

**Unresolved Cases:**
- None. All cases are now fully covered by the shared skill.

**Observations:**
- The trajectory **H01** successfully reached the goal with a reward of 1, confirming the validity of the observed rules. All adjustments are now standardized through the shared skill.

**Caveats:**
- The rules apply only to the observed cases. All scenarios are now handled by the shared skill.
