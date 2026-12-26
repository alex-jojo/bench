---
name: state-prediction-tk10-h12
description: |
  Skill: Valve Action Rules Based on Reused Tank Comparison Adjustment Logic
---

## Skill: Valve Action Rules Based on Reused Tank Comparison Adjustment Logic

**Supported Rules:**
1. **Valve V2 (B-C):**
   - **Equal (B=C):** [reuse skill: tank-comparison-adjustment | when: V2 is opened and B=C | provides: B and C adjustments]
   - **Low (B < C):** [reuse skill: tank-comparison-adjustment | when: V2 is opened and B < C | provides: B and C adjustments]
   - **High (B > C):** [reuse skill: tank-comparison-adjustment | when: V2 is opened and B > C | provides: B and C adjustments]

2. **Valve V3 (C-D):**
   - **Equal (C=D):** [reuse skill: tank-comparison-adjustment | when: V3 is opened and C=D | provides: C and D adjustments]
   - **Low (C < D):** [reuse skill: tank-comparison-adjustment | when: V3 is opened and C < D | provides: C and D adjustments]
   - **High (C > D):** [reuse skill: tank-comparison-adjustment | when: V3 is opened and C > D | provides: C and D adjustments]

3. **Valve V1 (A-B):**
   - **Equal (A=B):** [reuse skill: tank-comparison-adjustment | when: V1 is opened and A=B | provides: A and B adjustments]
   - **Low (A < B):** [reuse skill: tank-comparison-adjustment | when: V1 is opened and A < B | provides: A and B adjustments]
   - **High (A > B):** [reuse skill: tank-comparison-adjustment | when: V1 is opened and A > B | provides: A and B adjustments]

**Applicability:**
- These rules rely on the standardized `tank-comparison-adjustment` skill to handle comparison logic and tank-level adjustments. The reuse ensures consistent behavior across all valve types and comparison outcomes.

**Unresolved Cases:**
- The `tank-comparison-adjustment` skill's rules may not fully capture all edge cases, such as indirect tank interactions (e.g., V2 affecting D). Further validation is required for complex scenarios.

**Workflow:**
1. **Determine Valve:** Identify the valve being opened (V1, V2, or V3).
2. **Reuse Adjustment Logic:** Apply the `tank-comparison-adjustment` skill to determine comparison type (HIGH, EQUAL, LOW) and compute adjustments for the connected tanks.
3. **Simultaneous Changes:** Apply all adjustments at once. If any tank's level drops below zero, set it to zero.

**Verification:**
- Confirm the comparison type matches the observed tank levels.
- Validate that adjustments align with the `tank-comparison-adjustment` skill's rules.
- Ensure all changes are applied simultaneously and clamped to zero if necessary.

**Constraints / Guardrails:**
- Only the specified valve is active; others remain unchanged.
- Adjustments are limited to -1, 0, or +1 per tank.
- Clamping to zero prevents negative levels.

**Output:**
- Updated levels of all four tanks after applying the valve's adjustment.
